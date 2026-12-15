# Open Ambilight Classic

[Launch Classic](https://eric-rolph.github.io/open-ambilight-classic/) · [Scenes](https://eric-rolph.github.io/open-ambilight-classic/#scenes) · [Music Director](https://eric-rolph.github.io/open-ambilight-classic/#music) · [3D Designer](https://eric-rolph.github.io/open-ambilight-classic/#designer)

> **Consumer & desktop addressable LED studio** — zero-install browser control for PC motherboard ARGB (`WebHID` for MSI & ASUS), USB Adalight/TPM2 strips (`Web Serial`), WLED Wi-Fi controllers, screen edge lighting, a 43-scene light show, **Music Director**, and a **3D Home & Stage Designer** (plus `bridge.py` for OpenRGB, DDP, Art-Net, sACN, and LAN phone control).
>
> **Looking for commercial production lighting?** See **[Open Ambilight Studio 6](https://github.com/eric-rolph/open-ambilight)** ([live app](https://eric-rolph.github.io/open-ambilight/)) — the dedicated production console with a 400-fixture WebGL 2 stage, video walls, followspot, GDTF/MVR/OTIO workflows, and DMX/Art-Net/sACN/timecode output.

[Rehearse the Red Rocks studies](docs/red-rocks.md) · [Linear waves](https://eric-rolph.github.io/open-ambilight-classic/?show=waves&at=41#designer) · [Sandstone](https://eric-rolph.github.io/open-ambilight-classic/?show=sandstone&at=44#designer) · [Profile texture](https://eric-rolph.github.io/open-ambilight-classic/?show=breakup&at=24#designer)

Start in the simulator. Use **Outputs** to set the strip length, controller and calibration. **Effects** adjusts color and timing. **Settings** contains profiles, backups, scheduling and the Simple or Pro interface.

- Browse the 43 scenes by category. Click the star to add a favorite, or use Playlist for rotating looks.
- [Score music](docs/classic-music.md) from a local file or follow tab audio, system sound or a microphone. Check the timeline, change palettes and timing, then preview the same show on your 3D set.
- [Build a 3D scene](docs/classic-scene-format.md) using the house, theatre and stage templates. Import a building footprint, draw a light run, fit fixtures to a structure, or adapt the old 2D plan. Keep the [scene JSON](src/classic/model.schema.json) and music show JSON together. Save audio separately.

Classic uses a primary strip for hardware output. Extra fixture targets and DMX addresses are planning data. The stage and home templates are illustrative. Verify actual venue dimensions, fixture profiles, electrical loads and show timing independently.

Classic is independently developed. Product names identify external equipment and services. No vendor affiliation or endorsement is claimed. Our MIT license covers project code. Check the [third-party notices](https://eric-rolph.github.io/open-ambilight-classic/third-party-notices.txt) and obtain permission for any show, library or media you redistribute.

## Development

Run `npm ci` followed by `npm run dev`. Run `npm test`, `npx tsc --noEmit`, and `npm run build` to verify the production bundle.

The original v5 source remains available at [3d95fe4](https://github.com/eric-rolph/open-ambilight-classic/tree/3d95fe4).

<details>
<summary>Original controller guide for older versions</summary>

# ⚡ Open Ambilight v2.0 Studio

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](https://opensource.org/licenses/MIT)
[![WebHID API](https://img.shields.io/badge/WebHID-MSI%20Mystic%20Light-00e5ff.svg)](https://developer.mozilla.org/en-US/docs/Web/API/WebHID_API)
[![Web Serial API](https://img.shields.io/badge/Web%20Serial-Adalight-brightgreen.svg)](https://developer.mozilla.org/en-US/docs/Web/API/Web_Serial_API)
[![PWA Ready](https://img.shields.io/badge/PWA-Installable-purple.svg)](https://web.dev/progressive-web-apps/)
[![TypeScript](https://img.shields.io/badge/TypeScript-5.x-blue.svg)](https://www.typescriptlang.org/)
[![Vite](https://img.shields.io/badge/Vite-8.x-646CFF.svg)](https://vitejs.dev/)

> **Universal in-browser addressable LED Studio for MSI Motherboard ARGB (`JARGB_V2`), USB Adalight strips, Screen Mirroring, Music Visualizer, Multi-Zone Strip Painter, and 23-Scene Light Show — Windows 11 to Android OS.**

🔗 **Live Web App:** [https://eric-rolph.github.io/open-ambilight-classic/](https://eric-rolph.github.io/open-ambilight-classic/)

---

## 🌟 Overview

**Open Ambilight** is a modern, zero-install Web Application and Progressive Web App (PWA) designed to control USB-connected Ambilight LED Strip Kits (WS2812B, SK6812, WS2811, Arduino / CH340) directly from your browser at a rock-solid 60 FPS.

Using the standard W3C **Web Serial API**, you can plug your LED strip into any Windows 11 PC (Chrome, Edge, Opera, or Brave) or Android device via USB-OTG, open the web app, click **"Connect USB Strip"**, and immediately control your lights with zero drivers or background Python software required!

---

## ✨ Features

### 🎮 1. The 23-Scene Light Show
Every scene is rendered in real-time with sub-pixel physics, collision dynamics, and authentic color calibration:
* **Retro Games:**
  * 🍄 **Super Mario Bros.** — Mario hits the pulsing Question block, releases the bouncing Starman, and sprints invincible in flashing rainbow glory to the castle flagpole!
  * 🦔 **Sonic the Hedgehog** — Sonic revs his Spin Dash with friction sparks, scoops up spinning golden rings, slams a red spring bumper, and smashes Badniks!
  * 🟡 **1D Pac-Man Arcade Chase** — Pac-Man chomping dots while pursued by ghosts; eats a flashing Power Pellet and turns to hunt the blue ghosts!
  * 🐸 **Frogger: Highway & River** — Neon lime-green frog hops rhythmically across multi-lane rushing traffic, navigates river logs, and lands on the goal lilypad.
  * 🐍 **1D Snake Game Auto-Hunter** — Autonomous growing rainbow snake slithering across the strip, hunting apples and growing longer.
* **Arcade Action:**
  * 🎯 **Nerf Dart Dueling Blasters** — Opposite-end duels with authentic blue foam, scarlet rubber tips, variable flight velocities, and snappy kinetic collision explosions!
  * 🧱 **1D Breakout Brick-Smasher** — Paddle ball tracking with shattering rainbow brick particle showers.
  * 🐉 **Dragon vs. Phoenix Beam Clash** — Azure dragon breath vs. crimson phoenix plasma in a crackling energy tug-of-war.
  * 🚀 **Micro Spaceship Dogfight** — Two fighters executing tactical evasive maneuvers and red laser bursts with shield impacts.
  * 🚨 **Rainbow KITT Scanner** — Knight Rider cyclon scanner with chromatic trails and turnaround afterburner flares.
* **Cosmic & Particle Physics:**
  * ⚛️ **Large Hadron Collider** — Counter-rotating relativistic proton beams smashing in a brilliant subatomic quark shower.
  * 🌌 **Black Hole Accretion Disk** — Gravitational matter spiral into an event horizon erupting into relativistic quasar plasma jets.
  * 🌀 **Wormhole Portal Teleportation** — Aperture-style blue and orange portals with velocity-preserved light packet teleportation.
  * 🎱 **Elastic Rainbow Billiards** — Physics-accurate conservation of momentum across colored billiard spheres.
  * 📊 **Rainbow Quicksort Visualizer** — Live randomized color spectrum sorted using animated pivot comparisons.
  * 🚀 **Warp-Drive Hyper-Chase** — Relativistic starfield accelerating toward hyper-speed light warp with blue-shifted compression.
* **Ambient & Flow:**
  * 🌌 **Hyper-Breathing Aurora** — Deep multi-phase northern lights with subtle stellar sparkles.
  * 💥 **Supernova Shockwaves** — Core-collapse stellar detonations blasting expanding neon shock rings.
  * ☄️ **Dueling Laser Comets** — Twin high-speed comets with chromatic ion tails sweeping across the strip.
  * 🧬 **Double-Helix DNA Weave** — Two counter-scrolling intertwining wave ribbons simulating a rotating 3D DNA molecule.
  * ⚡ **Electric Lightning Storm** — High-voltage electric discharges with jagged leader strokes and fading afterglow.
  * 🎆 **Firework Mortar Shells** — Gravity-curved mortar launches bursting at their apex into glittering cascading crackles.
  * 🧪 **Thermal Lava Lamp Metaballs** — Heated thermal blobs floating, merging, and dividing with fluid surface tension.

---

### 🖥️ 2. Multi-Layout Live Hardware Simulator
* Switch between **Multi-Strip Grid** (e.g., `4 × 24 = 96 LEDs`), **3/4-Sided Monitor Perimeter Halo**, and **Linear Strip** with hover RGB pixel inspection and real-time UI + Hardware TX FPS telemetry.
* Built-in **1-Click Strip Diagnostic Test** (Solid Red → Green → Blue → White → Full Rainbow Sweep) to verify every physical LED end-to-end.

### 🎨 3. Full Pro Studio LED Controls
* **3 Hardware Output Backends:**
  1. **MSI Motherboard ARGB (Direct WebHID):** Zero-install browser control of MSI X870 / B850 / Z890 761-byte Mystic Light headers (`JARGB_V2_1`, `JARGB_V2_2`, `JARGB_V2_3`, `JAF_1`).
  2. **USB Serial Strip (Web Serial):** Direct Adalight protocol for Arduino / ESP32 / CH340 USB strips.
  3. **Wi-Fi / Local Companion Bridge (`bridge.py`):** Control your PC's motherboard ARGB or USB strip wirelessly from Android, iOS, or any desktop browser.
* **Custom Playlist Studio:** Toggle individual scenes in/out of rotation, **Shuffle Mode**, **★ Favorites**, quick category presets (All / Retro Games / Chill Ambient / Favorites), **Global Speed Slider (`0.25x–2.5x`)**, Scene Duration & Crossfade controls.
* **Multi-Stop Gradient Designer & Solid Moods:** Build 2–4 stop animated gradients (*Flow*, *Center Mirror*, *Breathe*, *Neon Chase*, *Static*), 8 curated gradient recipes, plus 16M-color picker & 9 solid mood presets.
* **Independent Multi-Zone Strip Painter:** Split your chain into 2, 3, 4 (`4 × 24`), or 6 independent strip zones with individual color, brightness, and on/off toggles.
* **Screen Ambilight Mirroring & Music Reactive FFT:** 3/4-sided `getDisplayMedia` capture with EMA smoothing, plus Microphone & Tab/System Audio visualizers (Spectrum, Bass Shockwave, Stereo VU).
* **Profiles, Power, Sleep Timer & Shortcuts:** Master Power/Blackout (`P`), Sleep Timer (15m–2h with smooth 30s fade-out), Custom Profile Save/Load/Export/Import JSON, White Balance RGB gains, Start LED offset, Reverse direction, and Gamma 2.2 correction.

### 📱 4. Cross-Platform for Windows 11 & Android OS
* **Windows 11 (Chrome, Edge, Opera, Brave):** Direct one-click USB connection via Web Serial API.
* **Android OS (USB-OTG):** Connect your Ambilight kit to your Android phone/tablet using a USB-OTG cable and control it in Chrome for Android!
* **Android OS (Wi-Fi Companion):** Run the included lightweight `python bridge.py` companion script on your PC to control your lights wirelessly from your phone's browser from anywhere on your home network!
* **PWA Installable:** Install as a standalone native app on Windows 11 and Android home screens.

---

## 🚀 Quick Start

### Option A: Use the Web App (No Install)
1. Open **[https://eric-rolph.github.io/open-ambilight-classic/](https://eric-rolph.github.io/open-ambilight-classic/)** in Chrome or Edge.
2. Plug your Ambilight USB kit into your PC or Android OTG adapter.
3. Click **"Connect USB Strip"** in the top-right corner.
4. Select your device's COM port (e.g., `USB-SERIAL CH340` or `Arduino`).
5. Your physical lights are now live!

### Option B: Run Locally from Source
```bash
# Clone the repository
git clone https://github.com/eric-rolph/open-ambilight-classic.git
cd open-ambilight-classic

# Install dependencies
npm install

# Start local development server
npm run dev
```

### Option C: Wi-Fi Remote Control for Android / Mobile (MSI ARGB or USB Strip)
Control your PC's motherboard `JARGB_V2_1` strip (or USB Serial strip) wirelessly from your Android phone or any browser:
```bash
# For MSI X870 / B850 / Z890 Motherboard ARGB (4x24 = 96 LEDs on JARGB_V2_1):
python bridge.py --msi-jargb 1 --msi-leds 96

# Or for a USB Serial Adalight strip:
python bridge.py --serial-port COM5 --baud 115200

# Opens local server at http://<YOUR-PC-IP>:8080
# Open that URL on your phone's mobile browser, pick "Wi-Fi / Local Bridge", and click Connect!
```

---

## 🔌 Universal Hardware Compatibility Matrix (v2.1)

### 1. Addressable LED Chipsets & Pixel Formats
* **All 6 RGB Byte Orders:** `RGB`, `GRB`, `BGR`, `BRG`, `RBG`, `GBR`
* **4-Channel RGBW Strips:** `GRBW` and `RGBW` with automatic RGB → RGBW white extraction (`SK6812 RGBW`, `WS2814`, `TM1814`)
* **Supported LED Chips:** `WS2812B` / `NeoPixel`, `SK6812` (RGB & RGBW), `WS2811` (12V `BRG`), `WS2813`, `WS2815` (12V dual-data), `APA102` / `SK9822` / `HD107S` (DotStar SPI), `UCS1903`
* **Safety:** Built-in **Smart Current / Power Limiter** (500 mA USB 2.0 → 3,000 mA Motherboard Header → 10,000 mA External PSU) + live amperage estimate + adjustable Gamma (`1.0–2.8`).

### 2. Motherboards & PC RGB Ecosystems
| Motherboard / Brand | How to Connect | Zero-Install? |
|---|---|---|
| **MSI 800-Series** (X870 / X870E / B850 / B840 / Z890 / B860) | **WebHID** (`MSI Motherboard ARGB`) or `bridge.py --msi-jargb 1` | Yes (Chrome/Edge) |
| **ASUS Aura USB** (ROG Strix / TUF / Prime / ProArt Z590–Z890, X570–X870, B550–B850) | **WebHID** (`ASUS Aura Motherboard`) or `bridge.py --openrgb` | Yes (Chrome/Edge) |
| **Gigabyte RGB Fusion 2.0, ASRock Polychrome, Older MSI, EVGA, Biostar** | `bridge.py --openrgb` (with live Device/Zone picker in the Web UI!) | Via OpenRGB SDK |
| **PC RGB Hubs & Peripherals** (Corsair iCUE, Razer Chroma ARGB, Lian Li, NZXT, Cooler Master, GPUs, RAM) | `bridge.py --openrgb` | Via OpenRGB SDK |

### 3. Microcontrollers & Dedicated LED Controllers
| Controller / Ecosystem | Protocol | Connection |
|---|---|---|
| **Arduino Uno / Nano / Mega, ESP32, ESP8266, RP2040 / Raspberry Pi Pico, Teensy, STM32** | **Adalight** & **TPM2** | **Web Serial** (direct USB / Android OTG) or `bridge.py --serial-port COMx --serial-protocol adalight\|tpm2` — flash [`firmware/open_ambilight_universal.ino`](./firmware/open_ambilight_universal.ino) |
| **WLED** (ESP32, ESP8266, Athom, QuinLED Dig-Uno/Dig-Quad, Gledopto, MagWLED) | **HTTP JSON** & **60 FPS UDP DRGB/DNRGB/DRGBW** | **Direct Wi-Fi** (`WLED Wi-Fi Controller`) or `bridge.py --wled-ip <IP>` |
| **QuinLED, Falcon, Kulp, FPP, xLights, ESPixelStick** | **DDP (UDP 4048)** | `bridge.py --ddp-ip <IP>` |
| **PixLite, Advatek, Madrix, Commercial DMX Pixel Controllers** | **Art-Net 4 (UDP 6454)** | `bridge.py --artnet-ip <IP> --artnet-universe 0` |
| **Falcon F16V4, Kulp, HolidayCoro, ESPixelStick, WLED** | **sACN / E1.31 (UDP 5568)** | `bridge.py --sacn-ip <IP> --sacn-universe 1` |

---

## 📜 License

Distributed under the **MIT License**. See [`LICENSE`](./LICENSE) for full details.

</details>
