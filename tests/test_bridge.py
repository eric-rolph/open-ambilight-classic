"""Bridge safety, rate-limiting, sACN framing, and env-var fallback checks."""

import argparse
import ctypes
import io
import json
import os
import socket
import struct
import threading
import unittest
from unittest.mock import MagicMock, Mock, patch

import bridge


class Request:
    def __init__(self, data: bytes) -> None:
        self.stream = io.BytesIO(data)
        self.response = bytearray()
        self.timeouts: list[float] = []

    def makefile(self, *_args):
        return self.stream

    def settimeout(self, timeout: float) -> None:
        self.timeouts.append(timeout)

    def sendall(self, data: bytes) -> None:
        self.response.extend(data)


class ClassicBridgeTests(unittest.TestCase):
    def setUp(self) -> None:
        self.serial = bridge.SerialBridge()
        self.serial._ser = Mock(is_open=True)
        self.serial._ser.write.side_effect = len
        self.wled = self._receiver(bridge.WledUdpBridge)
        self.ddp = self._receiver(bridge.DdpBridge)
        self.disabled = Mock(connected=False)
        self.openrgb = Mock(connected=True, target_label="RAM")
        self.state_store = bridge.BridgeStateStore()
        self.handler = bridge.make_handler(
            ".",
            self.serial,
            self.disabled,
            self.openrgb,
            self.wled,
            self.ddp,
            *([self.disabled] * 6),
            self.state_store,
            self.disabled,
            "http://localhost:8080",
            8080,
        )

    def _receiver(self, sender):
        udp = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        self.addCleanup(udp.close)
        udp.bind(("127.0.0.1", 0))
        udp.settimeout(1)
        driver = sender(*udp.getsockname())
        self.addCleanup(driver.close)
        driver.receive = lambda: udp.recv(65535)
        return driver

    def _post(self, path: str, body: bytes, *, content_type="application/json", content_length=None, extra_headers=""):
        cl = len(body) if content_length is None else content_length
        raw = (
            f"POST {path} HTTP/1.1\r\nHost: localhost:8080\r\n"
            f"Content-Type: {content_type}\r\nContent-Length: {cl}\r\n{extra_headers}\r\n"
        ).encode() + body
        req = Request(raw)
        self.handler(req, ("127.0.0.1", 49555), object())
        headers, payload = req.response.split(b"\r\n\r\n", 1)
        return int(headers.split()[1]), json.loads(payload), req.timeouts

    def test_json_control_endpoints_bounds_timeout_and_transfer_encoding(self):
        for path in ("/api/state", "/api/alert", "/api/openrgb/select"):
            status, body, timeouts = self._post(path, b"{}", extra_headers="Transfer-Encoding: chunked\r\n")
            self.assertEqual(status, 400)
            self.assertIn("Transfer-Encoding", body["error"])
            self.assertEqual(timeouts, [])

            status, body, timeouts = self._post(path, b"{}", content_length=16385)
            self.assertEqual(status, 400)
            self.assertEqual(timeouts, [])

            status, body, timeouts = self._post(path, b"{}", content_length=-1)
            self.assertEqual(status, 400)
            self.assertEqual(timeouts, [])

        for path, payload in (
            ("/api/state", b'{"brightness": 0.75}'),
            ("/api/alert", b'{"color": "#22d3ee", "duration": 1500}'),
            ("/api/openrgb/select", b'{"device_index": 0, "zone_index": 1}'),
        ):
            status, body, timeouts = self._post(path, payload)
            self.assertEqual(status, 200, body)
            self.assertTrue(body["ok"])
            self.assertEqual(timeouts, [2])
        self.openrgb.select_target.assert_called_once_with(0, 1)

    def test_frame_output_isolation_delivers_to_remaining_outputs_on_failure(self):
        self.serial._ser.write.side_effect = OSError("serial disconnected")
        rgb = b"\xaa\xbb\xcc\x11\x22\x33"
        status, body, timeouts = self._post("/api/frame", rgb, content_type="application/octet-stream")
        self.assertEqual(status, 502)
        self.assertIn("serial disconnected", body["error"])
        self.assertEqual(timeouts, [2])
        self.assertEqual(self.wled.receive(), b"\x02\x05" + rgb)
        self.assertEqual(self.ddp.receive()[10:], rgb)

    def test_sacn_packet_framing_and_universe(self):
        sacn = bridge.SacnBridge(None, start_universe=5)
        pkt = sacn._build_e131_packet(5, b"\xff\x80\x00")
        self.assertEqual(len(pkt), 126 + 3)
        self.assertEqual(pkt[0:16], b"\x00\x10\x00\x00ASC-E1.17\x00\x00\x00")
        self.assertEqual(struct.unpack(">H", pkt[113:115])[0], 5)
        self.assertEqual(pkt[126:], b"\xff\x80\x00")

    def test_hidapi_candidates_omit_personal_path_and_honor_env_var(self):
        self.assertTrue(all(not os.path.isabs(p) for p in bridge.DEFAULT_HIDAPI_PATHS))
        self.assertFalse(any("antigravity" in p.lower() or "ericr" in p.lower() for p in bridge.DEFAULT_HIDAPI_PATHS))
        fake_hid = MagicMock()
        fake_hid.hid_open.return_value = 0x1234
        with patch.dict(os.environ, {"OPENRGB_HIDAPI_DLL": "custom/hidapi.dll"}, clear=False):
            with patch.object(bridge.ctypes, "CDLL", return_value=fake_hid) as cdll:
                msi = bridge.Msi761Bridge(header="1", hw_leds=10)
                self.assertEqual(cdll.call_args_list[0].args, ("custom/hidapi.dll",))
                self.assertTrue(msi.connected)

    def test_ha_token_env_fallback_lock_and_monotonic_throttling(self):
        with patch.dict(os.environ, {"HA_TOKEN": "env-ha-secret"}, clear=False):
            ha = bridge.HomeAssistantBridge(url="http://127.0.0.1:8123", token=None, entity_id="light.desk")
            self.assertEqual(ha.token, "env-ha-secret")
            self.assertTrue(ha.connected)

        with patch.object(bridge.time, "monotonic", side_effect=[0.01, 0.04, 0.12]):
            govee = bridge.GoveeLanBridge(None, 4003)
            govee.ip = "127.0.0.1"
            govee._sock = Mock()
            self.assertEqual(govee.send_frame(b"\xff\x00\x00"), 1)
            self.assertEqual(govee.send_frame(b"\x00\xff\x00"), 1)
            self.assertEqual(govee.send_frame(b"\x00\x00\xff"), 1)
            self.assertEqual(govee._sock.sendto.call_count, 2)

        with patch.object(bridge.time, "monotonic", side_effect=[0.01, 0.03, 0.08]):
            lifx = bridge.LifxLanBridge(None, 56700)
            lifx.ip = "127.0.0.1"
            lifx._sock = Mock()
            self.assertEqual(lifx.send_frame(b"\xff\x00\x00"), 1)
            self.assertEqual(lifx.send_frame(b"\x00\xff\x00"), 1)
            self.assertEqual(lifx.send_frame(b"\x00\x00\xff"), 1)
            self.assertEqual(lifx._sock.sendto.call_count, 2)

        started = threading.Event()
        release = threading.Event()

        class FakeResp:
            def __enter__(self):
                return self

            def __exit__(self, *_args):
                return False

        def fake_urlopen(_req, timeout=None):
            started.set()
            release.wait(2)
            return FakeResp()

        ha = bridge.HomeAssistantBridge(url="http://127.0.0.1:8123", token="tok", entity_id="light.desk")
        with patch.object(bridge.urllib.request, "urlopen", side_effect=fake_urlopen):
            with patch.object(bridge.time, "monotonic", return_value=5.0):
                self.assertEqual(ha.send_frame(b"\xff\x00\x00"), 1)
                self.assertTrue(started.wait(1))
                self.assertEqual(ha.send_frame(b"\x00\xff\x00"), 0)
            release.set()
            for _ in range(50):
                with ha._lock:
                    if not ha._in_flight:
                        break
                threading.Event().wait(0.01)
            with ha._lock:
                self.assertFalse(ha._in_flight)

        # start_server passes HA_TOKEN env fallback when args.ha_token is None
        captured = {}

        class StopServe(Exception):
            pass

        def capture_handler(*args):
            captured["ha"] = args[10]
            raise StopServe()

        ns = argparse.Namespace(
            port=8080,
            audio_device=None,
            msi_jargb=None,
            msi_leds=120,
            hidapi_dll=None,
            openrgb=False,
            openrgb_host="127.0.0.1",
            openrgb_port=6742,
            openrgb_device=-1,
            openrgb_zone=-1,
            serial_port=None,
            serial_protocol="adalight",
            baud=115200,
            wled_ip=None,
            ddp_ip=None,
            artnet_ip=None,
            artnet_universe=0,
            sacn_ip=None,
            sacn_universe=1,
            govee_ip=None,
            lifx_ip=None,
            ha_url="http://127.0.0.1:8123",
            ha_token=None,
            ha_entity="light.desk",
        )
        with (
            patch.dict(os.environ, {"HA_TOKEN": "from-env"}, clear=False),
            patch.object(bridge, "TelemetryPoller"),
            patch.object(bridge, "AudioSpectrumCapture"),
            patch.object(bridge, "make_handler", side_effect=capture_handler),
        ):
            with self.assertRaises(StopServe):
                bridge.start_server(ns)
        self.assertEqual(captured["ha"].token, "from-env")


if __name__ == "__main__":
    unittest.main()
