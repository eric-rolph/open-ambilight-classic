# Open Ambilight Classic

Control the LED strip behind your monitor, inside your PC or around your house from a web page. Pick one of 43 light scenes, match the colors on your screen, follow music, or design a home or stage in 3D.

**[Open Classic](https://eric-rolph.github.io/open-ambilight-classic/)** · [Scenes](https://eric-rolph.github.io/open-ambilight-classic/#scenes) · [Music Director](https://eric-rolph.github.io/open-ambilight-classic/#music) · [3D Designer](https://eric-rolph.github.io/open-ambilight-classic/#designer)

You don't need any lights to try it. Classic starts in a simulator.

**Designing a concert or theatre show?** Use [Open Ambilight Studio 6](https://github.com/eric-rolph/open-ambilight) instead ([open Studio](https://eric-rolph.github.io/open-ambilight/)). It has a 400-fixture stage, video walls, followspot and professional lighting control.

> [!WARNING]
> **Set the current limit before you connect a strip.** It starts at 3,000 mA, more than an ordinary USB 2.0 or 3.0 port is rated for. In **Outputs → Power / Current Limiter**, choose 500 mA for a strip powered from USB 2.0 or 900 mA for USB 3.0. Choose **Unlimited** only with an external power supply that is rated for the whole strip. The limiter works from an estimate and does not measure the real current.
>
> Some scenes and music effects flash quickly.

## Try it

1. [Open Classic](https://eric-rolph.github.io/open-ambilight-classic/) and choose a scene. Click its star to add it to your favorites.
2. Open **Music director** and choose **Demo**. It starts muted, so use the speaker button to hear it.
3. Open **3D designer** and choose a project from **New layout**.

| Key | Action |
| --- | --- |
| `Space` | Play or pause |
| `←` `→` | Previous or next scene |
| `↑` `↓` | Brightness |
| `P` | Lights on or off |

## Connect your lights

1. Open **Outputs**. Set the LED count, chipset, wire color order and current limit to match your strip.
2. Choose your output, then select **Connect** and pick the device when the browser asks.
3. Run **Strip Test**. It shows red, green, blue, white and a rainbow, so you can spot a wrong color order or a dead section.

| What you have | What to choose, and what it needs |
| --- | --- |
| **USB strip kit, Arduino, ESP32 or Pico** | **USB Serial MCU (Adalight / TPM2)**. Use Chrome, Edge or Opera on a computer, or Chrome 148 or later on Android with a USB-OTG cable. Flash your own board with [this firmware](firmware/open_ambilight_universal.ino) |
| **Strip on an MSI motherboard** | **MSI Motherboard ARGB (WebHID)**. Use Chrome or Edge on Windows 11. For X870, X870E, B850, B840, Z890 and B860 boards, up to 240 LEDs. Close MSI Center and OpenRGB first |
| **Strip on an ASUS motherboard** | **ASUS Aura Motherboard (WebHID)**. Use Chrome or Edge on a computer. For Aura USB boards (ROG Strix, TUF, Prime, ProArt) from Z590–Z890, X570–X870 and B550–B850. Close Armoury Crate and OpenRGB first |
| **WLED controller on Wi-Fi** | **WLED Wi-Fi Controller (Direct)**. Use a [local copy](#development) of Classic, because browsers block the hosted page from reaching it. The [bridge](#use-the-bridge) also works, and is faster |
| **Anything else** | **Universal Bridge (OpenRGB / UDP / DMX)**. Run the [bridge](#use-the-bridge), a small program on your PC |

The motherboard options write straight to the board's own lighting controller. The browser asks you to pick the device first, and only one program can use it at a time.

### Supported strips

Check the voltage printed on your strip. Its power supply must match.

| Chip | Wire color order |
| --- | --- |
| WS2812B, NeoPixel, SK6812, WS2813 (5 V), WS2815 (12 V) | `GRB` |
| SK6812 RGBW, WS2814, TM1814 (four channels) | `GRBW` or `RGBW`. White is worked out from the color |
| WS2811, UCS1903 (12 V) | `BRG` |
| APA102, SK9822, HD107S (5 V) | `BGR` |

`RGB`, `RBG` and `GBR` are also available.

## Use the bridge

`bridge.py` runs on your PC. It lets a phone control the lights, and it reaches brands and controllers that a browser can't.

> [!CAUTION]
> The bridge has no password and accepts commands from any device that can reach your PC. Run it only on a network you trust, and don't expose it to the internet.

You need Git, Node.js and Python 3.

```bash
git clone https://github.com/eric-rolph/open-ambilight-classic.git
cd open-ambilight-classic
npm ci
npm run build

# Example: 96 LEDs on the first MSI header
python bridge.py --msi-jargb 1 --msi-leds 96
```

The bridge prints a phone address such as `http://<YOUR-PC-IP>:8080`. Open it, choose **Universal Bridge** in **Outputs** and connect.

| What you have | Start the bridge with |
| --- | --- |
| **MSI motherboard header** | `--msi-jargb 1 --msi-leds 96` (needs the HIDAPI library) |
| **ASUS, Gigabyte, ASRock, older MSI, Corsair, Razer, Lian Li, NZXT, graphics cards, RAM** | `--openrgb` (needs OpenRGB running, and `pip install openrgb-python`) |
| **USB strip or board** | `--serial-port COM5 --baud 115200`. Add `--serial-protocol tpm2` for TPM2 (needs `pip install pyserial`) |
| **WLED** (ESP32, ESP8266, QuinLED, Gledopto) | `--wled-ip <IP>` |
| **QuinLED, Falcon, Kulp, FPP, xLights, ESPixelStick** (DDP) | `--ddp-ip <IP>` |
| **PixLite, Advatek, Madrix, DMX pixel controllers** (Art-Net) | `--artnet-ip <IP> --artnet-universe 0` |
| **Falcon F16V4, Kulp, HolidayCoro, ESPixelStick, WLED** (sACN / E1.31) | `--sacn-ip <IP> --sacn-universe 1` |
| **Govee, LIFX or Home Assistant lights** | `--govee-ip <IP>`, `--lifx-ip <IP>`, or `--ha-url` with `--ha-entity`. Keep the Home Assistant token in the `HA_TOKEN` environment variable |

Run `python bridge.py --help` for every option.

## What you can make

- **A light show.** Browse the 43 scenes by category, or use **Playlist** for rotating looks. **Effects** adjusts color and timing.
- **Screen edge lighting.** Open **Screen** and share your screen. The strip follows its edges.
- **Zones.** **Painter** and **Zones** color parts of the strip separately. Like **Screen**, they belong to the Pro interface.
- **A show for a song.** [Score music](docs/classic-music.md) from a local file, or follow tab audio, system sound or a microphone. Check the timeline, change palettes and timing, then preview the same show on your 3D set.
- **A 3D scene.** [Build one](docs/classic-scene-format.md) from the house, theatre and stage templates. Import a building footprint, draw a light run, fit fixtures to a structure, or adapt the old 2D plan.
- **A concert study.** [Rehearse the Red Rocks studies](docs/red-rocks.md): [Linear waves](https://eric-rolph.github.io/open-ambilight-classic/?show=waves&at=41#designer), [Sandstone](https://eric-rolph.github.io/open-ambilight-classic/?show=sandstone&at=44#designer) and [Profile texture](https://eric-rolph.github.io/open-ambilight-classic/?show=breakup&at=24#designer).

Keep the [scene JSON](src/classic/model.schema.json) and music show JSON together, and save audio separately. **Settings** holds profiles, backups, scheduling and the Simple or Pro interface.

## Limits

- Classic sends light to one primary strip. Extra fixture targets and DMX addresses are planning data.
- The stage and home templates are illustrative. Verify actual venue dimensions, fixture profiles, electrical loads and show timing independently.

## Development

The project is checked with Node.js 24.

```bash
npm ci
npm run dev
```

Run `npm test`, `npx tsc --noEmit` and `npm run build` to verify the production bundle.

The [guide for older versions](docs/v2-guide.md) describes version 2 and its 23 scenes. The original v5 source remains available at [3d95fe4](https://github.com/eric-rolph/open-ambilight-classic/tree/3d95fe4).

## License

Our [MIT license](LICENSE) covers project code. Check the [third-party notices](https://eric-rolph.github.io/open-ambilight-classic/third-party-notices.txt) and obtain permission for any show, library or media you redistribute.

Classic is independently developed. Product names identify external equipment and services. No vendor affiliation or endorsement is claimed.
