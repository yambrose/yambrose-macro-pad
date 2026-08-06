# Yambrose's Macro Pad V1

A 12-key macropad with a rotary encoder, built around a Raspberry Pi Pico and running KMK on CircuitPython. The stock
keymap is a two-layer Blender setup (for my own use):
numpad view navigation on one layer, edit-mode tools on the other.

Everything needed to order the board and build one is in this repo: KiCad source, fabrication outputs, and the firmware
keymap.

<details>
  <summary><strong>Images</strong></summary>
  <div style="display: flex; flex-direction: row; flex-wrap: wrap; gap: 10px;">
    <img src="imgs/preview-1.png" alt="Preview 1" style="max-width: 400px;" />
    <img src="imgs/preview-2.png" alt="Preview 2" style="max-width: 400px;" />
    <img src="imgs/preview-3.png" alt="Preview 3" style="max-width: 400px;" />
  </div>
</details>

## Contents

| Path                   | What it is                                                   |
|------------------------|--------------------------------------------------------------|
| `MacroPadV1.kicad_pro` | KiCad 10 project file                                        |
| `MacroPadV1.kicad_sch` | Schematic                                                    |
| `MacroPadV1.kicad_pcb` | Board layout                                                 |
| `Gerbers/`             | Gerbers + drill files, ready to send to a fab house          |
| `svgs/`                | Board outline and adhesive-layer SVGs (plate/case reference) |
| `MacroPadV1.step`      | 3D model of the bare board                                   |
| `firmware/code.py`     | KMK keymap — copy to the root of the CIRCUITPY drive         |

## Specs

### Board

| Property              | Value                        |
|-----------------------|------------------------------|
| Dimensions            | 84.05 × 86.05 mm             |
| Layers                | 2 (F.Cu / B.Cu)              |
| Thickness             | 1.6 mm FR4                   |
| Min track / clearance | 0.2 mm / 0.2 mm              |
| Min drill             | 0.8 mm                       |
| Surface finish        | not specified (HASL is fine) |
| Components            | All through-hole             |

### Bill of materials

| Qty | Part                          | Footprint / notes                                                       |
|-----|-------------------------------|-------------------------------------------------------------------------|
| 1   | Raspberry Pi Pico             | Soldered via 2×20 2.54 mm headers (`ScottoKeebs_MCU:Raspberry_Pi_Pico`) |
| 1   | Custom PCB                    | This repo                                                               |
| 1   | EC11 rotary encoder w/ switch | Alps EC11E vertical, 20 mm shaft                                        |
| 12  | 1N4148 diode                  | **Through-hole DO-35, 7.62 mm pitch** — see note below                  |
| 12  | MX-compatible key switch      | Akko on the original build; any 5-pin PCB-mount MX switch               |
| 12  | Cherry MX keycaps             | 3D printed in ABS on the original build                                 |
| 1   | USB-C daughterboard           | Breaks out VCC / GND / D+ / D−                                          |
| 3   | Case pieces                   | Snap-in enclosure: bottom casing, middle plate, upper shell             |

> **Diode footprint**: the schematic symbol is `1N4148W`, but the board uses the
> through-hole `D_DO-35_SOD27_P7.62mm_Horizontal` footprint. `1N4148W` is the
> SOD-123 surface-mount variant and **will not fit**. Order plain through-hole
> `1N4148` in DO-35.

> **Case files**: the 3-piece enclosure and the keycaps are not in this repo
> yet. `svgs/MacroPadV1-Edge_Cuts.svg` gives the exact board outline if you want
> to model your own.

### Where to buy

Parts the original build sourced from AliExpress (any equivalent supplier works — just double-check the diode package
per the note above):

- 1N4148 diodes (through-hole, DO-35) — [listing](https://www.aliexpress.com/item/1005002339916163.html)
- EC11 type rotary encoder — [listing](https://www.aliexpress.com/item/1005007737001031.html)
- USB-C breakout board (female) — [listing](https://www.aliexpress.com/item/1005012312724135.html)
- Akko key switches (MX-compatible) — [listing](https://www.aliexpress.com/item/1005007666281901.html)

Keycaps were 3D printed as blank ABS Cherry MX caps (sand lightly after printing).

### Firmware

| Item             | Version / detail                                  |
|------------------|---------------------------------------------------|
| CircuitPython    | 10.2.1 (2026-05-13 build) for `raspberry_pi_pico` |
| KMK              | `kmk/` copied to the CIRCUITPY root               |
| KMK modules used | `Layers`, `EncoderHandler`                        |
| Keymap           | `firmware/code.py`                                |

## Building one

### 1. Order the PCB

Zip the contents of `Gerbers/` and upload it to any fab house. The defaults work: 2 layers, 1.6 mm, HASL. The folder
contains the eight Gerber layers, the
`.gbrjob` job file, and both drill files (`-PTH.drl`, `-NPTH.drl`).

These Gerbers were plotted from the committed `.kicad_pcb` and match it exactly.

### 2. Assemble

Solder in roughly this order — shortest components first:

1. **Diodes** — 12× 1N4148 (DO-35). The black band (cathode) faces the row trace; the anode faces the switch. See the
   diode table below.
2. **Raspberry Pi Pico** — 2×20 headers, or solder it flush to the board.
3. **Rotary encoder** — EC11, top edge of the board.
4. **Key switches** — 12× MX. Fit the plate first if your case has one.
5. **USB-C daughterboard** — see the wiring table below.

### 3. Flash the firmware

1. Hold **BOOTSEL** on the Pico, plug it into USB, and release. An `RPI-RP2`
   drive appears.
2. Download the CircuitPython `.uf2` for the Raspberry Pi Pico from
   <https://circuitpython.org/board/raspberry_pi_pico> and drop it onto
   `RPI-RP2`. The Pico reboots as a `CIRCUITPY` drive.
3. Download KMK from <https://github.com/KMKfw/kmk_firmware> and copy the
   `kmk/` folder to the root of `CIRCUITPY`.
4. Copy `firmware/code.py` to the root of `CIRCUITPY`.

KMK runs `code.py` on every save and on every boot, so edits to the keymap take effect as soon as you save the file.
`boot.py` and `settings.toml` are not used.

## Key grid (physical layout)

```
        Col 0   Col 1   Col 2   Col 3
Row 0    SW2     SW3     SW4     SW5     (top row)
Row 1    SW6     SW7     SW8     SW9     (middle row)
Row 2    SW10    SW11    SW12    SW13    (bottom row)
```

## Keymap

Two layers, both aimed at Blender. The bottom-right key (SW13) is the layer cycle key on every layer: on NAV it is
`TG(1)`, and on MODEL it is `TRNS`, so the press falls through to that same `TG(1)` and toggles back.

### Layer 0 — NAV (Blender numpad views)

|       | Col 0           | Col 1              | Col 2               | Col 3             |
|-------|-----------------|--------------------|---------------------|-------------------|
| Row 0 | Top — `NP7`     | Orbit Up — `NP8`   | Persp/Ortho — `NP5` | Camera — `NP0`    |
| Row 1 | Orbit L — `NP4` | Frame All — `Home` | Orbit R — `NP6`     | View Sel — `,`    |
| Row 2 | Front — `NP1`   | Orbit Dn — `NP2`   | Back — `Ctrl+NP1`   | → Layer — `TG(1)` |

### Layer 1 — MODEL (edit-mode tools)

|       | Col 0         | Col 1           | Col 2               | Col 3             |
|-------|---------------|-----------------|---------------------|-------------------|
| Row 0 | Grab — `G`    | Rotate — `R`    | Scale — `S`         | Edit Mode — `Tab` |
| Row 1 | Extrude — `E` | Inset — `I`     | Loop Cut — `Ctrl+R` | Box Select — `B`  |
| Row 2 | Merge — `M`   | Make Face — `F` | Delete — `X`        | → Layer — `TRNS`  |

### Encoder actions

| Layer | CCW              | CW                    | Push              |
|-------|------------------|-----------------------|-------------------|
| NAV   | Zoom out — `NP-` | Zoom in — `NP+`       | Flip view — `NP9` |
| MODEL | Undo — `Ctrl+Z`  | Redo — `Ctrl+Shift+Z` | Shading pie — `Z` |

## Pinout

### Raspberry Pi Pico

| Pico Pin | GPIO   | Signal | Connects To                    |
|----------|--------|--------|--------------------------------|
| 4        | GPIO2  | Row 0  | D1 K, D2 K, D3 K, D4 K         |
| 5        | GPIO3  | Row 1  | D5 K, D6 K, D7 K, D8 K         |
| 6        | GPIO4  | Row 2  | D9 K, D10 K, D11 K, D12 K      |
| 17       | GPIO13 | ENC_SW | SW1 (encoder pushbutton S1)    |
| 19       | GPIO14 | ENC_B  | SW1 B (encoder channel B)      |
| 20       | GPIO15 | ENC_A  | SW1 A (encoder channel A)      |
| 21       | GPIO16 | Col 0  | SW2.2, SW6.2, SW10.2           |
| 22       | GPIO17 | Col 1  | SW3.2, SW7.2, SW11.2           |
| 24       | GPIO18 | Col 2  | SW4.2, SW8.2, SW12.2           |
| 25       | GPIO19 | Col 3  | SW5.2, SW9.2, SW13.2           |
| 42       | GND    | GND    | Encoder S2, Encoder C (common) |

### Matrix topology

- **Rows**: GPIO2, GPIO3, GPIO4 (inputs with internal pull-ups)
- **Columns**: GPIO16, GPIO17, GPIO18, GPIO19 (outputs, driven low to scan)
- **Diode direction**: Cathode on row, Anode on switch pin 1
- **Scan direction**: COL2ROW (columns driven, rows read)

### Rotary encoder

| Encoder Pin | Signal | Pico Pin | GPIO   |
|-------------|--------|----------|--------|
| A           | ENC_A  | 20       | GPIO15 |
| B           | ENC_B  | 19       | GPIO14 |
| C (common)  | GND    | -        | GND    |
| S1 (switch) | ENC_SW | 17       | GPIO13 |
| S2 (switch) | GND    | -        | GND    |

### Diodes (through-hole)

| Diode | Connects Switch | Anode (A) goes to... | Cathode (K) goes to... |
|-------|-----------------|----------------------|------------------------|
| D1    | SW2             | SW2.1                | Row 0 (GPIO2)          |
| D2    | SW3             | SW3.1                | Row 0 (GPIO2)          |
| D3    | SW4             | SW4.1                | Row 0 (GPIO2)          |
| D4    | SW5             | SW5.1                | Row 0 (GPIO2)          |
| D5    | SW6             | SW6.1                | Row 1 (GPIO3)          |
| D6    | SW7             | SW7.1                | Row 1 (GPIO3)          |
| D7    | SW8             | SW8.1                | Row 1 (GPIO3)          |
| D8    | SW9             | SW9.1                | Row 1 (GPIO3)          |
| D9    | SW10            | SW10.1               | Row 2 (GPIO4)          |
| D10   | SW11            | SW11.1               | Row 2 (GPIO4)          |
| D11   | SW12            | SW12.1               | Row 2 (GPIO4)          |
| D12   | SW13            | SW13.1               | Row 2 (GPIO4)          |

**Orientation**: The black band (cathode/K) faces the row side. The anode/A faces the switch.

## USB-C daughterboard

The USB-C daughterboard connects to the Pico instead of using the Pico's onboard micro USB port. Wire as follows:

| Daughterboard | Pico                  |
|---------------|-----------------------|
| VCC (5V)      | Pin 40 (VBUS)         |
| GND           | Pin 38 (GND)          |
| D+            | TP2 (bottom test pad) |
| D-            | TP3 (bottom test pad) |

> **Note**: TP2 and TP3 are small test pads on the bottom of the Pico board, located near the micro USB port. These
> carry the USB data lines from the RP2040. Soldering to these requires care — use thin wire and avoid bridging.

## Working on the design in KiCad

The project was made with **KiCad 10.0.2**. Symbols and footprints are embedded in the `.kicad_sch` and `.kicad_pcb`, so
both files open and plot correctly on a fresh install with no extra libraries. You only need the third-party libraries
below if you want to re-link parts or place new ones:

| Library                 | Used for                               |
|-------------------------|----------------------------------------|
| ScottoKeebs             | `Raspberry_Pi_Pico` symbol + footprint |
| keyswitch-kicad-library | MX switch footprints                   |
| KiCad-RP-Pico           | Alternate Pico symbol/footprint        |

The ScottoKeebs library path is referenced through a KiCad environment variable. Note that the symbol library table and
the 3D model paths in the board use two **different** spellings of it — `SCOTTOKEEPS_KICAD` and `SCOTTOKEEBS_KICAD`. If
you want the Pico to show up in the 3D viewer, define both to the same path under *Preferences → Configure Paths*.

### Regenerating the fabrication outputs

These two commands reproduce the committed `Gerbers/` contents byte-for-byte (apart from the timestamp in each file's
header):

```
kicad-cli pcb export gerbers --board-plot-params -o Gerbers MacroPadV1.kicad_pcb

kicad-cli pcb export drill --format excellon --excellon-separate-th `
  --excellon-zeros-format suppressleading --excellon-oval-format route `
  --excellon-units mm -o Gerbers MacroPadV1.kicad_pcb
```

(The backticks are PowerShell line continuations; use `\` on a POSIX shell or put it all on one line.)

### Design status

DRC reports 0 unconnected items and 45 warnings, all of them acknowledged with local overrides: 43 × silkscreen clipped
by solder mask (the Pico's outline running under its own pads) and 2 × isolated copper fill. None affect manufacturing.

## Known issues

- **View Selected does nothing.** The NAV layer's Row 1 / Col 3 key is
  `KC.COMMA` in `firmware/code.py`, which sends a normal comma. Blender's View Selected is bound to numpad period —
  change it to `KC.KP_DOT` to fix.
- **Diode symbol/footprint mismatch.** The symbol says `1N4148W` (SOD-123 SMD)
  but the footprint is DO-35 through-hole. The footprint is what the board actually has; buy through-hole diodes.
- **No case files.** The 3-piece enclosure and keycap models aren't published here yet.

## License

The hardware design and the keymap in this repo are released under the MIT License — see [LICENSE](LICENSE).

KMK itself is GPLv3 and is **not** included here; download it separately from the upstream project when flashing.
