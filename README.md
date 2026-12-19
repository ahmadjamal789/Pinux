# PiCube

**A small, see-through Linux mini PC built around the Raspberry Pi 5.** Plug it into any screen and use it for PCB design, 3D CAD and programming.

<img width="1366" height="728" alt="image" src="https://github.com/user-attachments/assets/12fa4d82-537c-4bae-8c97-d3562acae146" />


**Source CAD (Onshape):** https://cad.onshape.com/documents/cd4be81c39263b6f18447365/w/f8ac6a11bc80319844636487/e/5829d82b196c4f0198bc4382


---

## Contents

1. [About](#about)
2. [Gallery](#gallery)
3. [How the design evolved](#how-the-design-evolved)
4. [Specs](#specs)
5. [Components](#components)
6. [Case design](#case-design)
7. [Dimensions](#dimensions)
8. [Cooling](#cooling)
9. [Materials](#materials)
10. [Wiring](#wiring)
11. [Bill of materials](#bill-of-materials)
12. [CAD files](#cad-files)
13. [How to build it](#how-to-build-it)
14. [Software setup](#software-setup)
15. [Challenges and lessons](#challenges-and-lessons)
16. [Status and next steps](#status-and-next-steps)

---

## About

PiCube is a compact desktop computer in a custom case I designed in Onshape. A black 3D-printed chassis holds everything, and smoked acrylic side panels and lid let you see the tower cooler and its RGB fans inside.

**What I use it for**
- PCB design in **KiCad**
- 3D CAD in **Onshape** (rockets, engines, enclosures)
- **Programming**

**Highlights**
- Raspberry Pi 5 with **8 GB RAM**
- **NVMe SSD** mounted under the Pi
- **Tower cooler with 2 RGB fans**: air in at the front, out at the back
- **OLED status screen** built into the lid
- **Speaker** with an I2S amplifier
- **40-pin GPIO port** on the side for projects
- Opens with **4 screws**: lift the lid, slide the side panels out

---

## Gallery

 Inside, panels and lid off |
|<img width="1366" height="728" alt="Screenshot from 2026-12-04 04-01-14" src="https://github.com/user-attachments/assets/0cf7cc70-9a10-4bb0-aaf3-e0c7eeba503b" />
 |

| Front | Back |
|---|---|
| <img width="1366" height="728" alt="image" src="https://github.com/user-attachments/assets/9b9c0e5d-8432-469f-834e-eda509e3e9ab" /> | <img width="1366" height="728" alt="image" src="https://github.com/user-attachments/assets/d510c329-efac-4ff3-8f67-1e78127e1006" />|

| Right side (GPIO) | Left side (HDMI) |
|---|---|
| <img width="1366" height="728" alt="image" src="https://github.com/user-attachments/assets/71e9f75c-b103-4d37-885a-662bfb977c79" /> | <img width="1366" height="728" alt="image" src="https://github.com/user-attachments/assets/20b34f64-562e-4441-9fc8-4544ce839212" /> |

| Top (OLED) | Exploded view |
|---|---|
| <img width="1366" height="728" alt="image" src="https://github.com/user-attachments/assets/0d7ee6fb-d232-481c-88a2-579168d5e44d" />|<img width="1366" height="728" alt="image" src="https://github.com/user-attachments/assets/2fe2e2bf-ed7f-46a1-a87e-8566a0ac9afd" />|

<!-- Take these screenshots in your Onshape Assembly and save them in images/case/ -->

---



## Specs

| | |
|---|---|
| **Computer** | Raspberry Pi 5, 8 GB RAM |
| **Storage** | NVMe SSD (512 GB, M.2 2280) + microSD |
| **Cooling** | Tower heatsink + 2 PWM RGB fans |
| **Display** | 0.96" OLED status screen (in the lid) |
| **Audio** | 1 × 3 W speaker with MAX98357A I2S amplifier |
| **Outside size** | 100 × 72 × 93 mm (+ rubber feet) |
| **Chassis** | MJF PA12 nylon, black (3D printed) |
| **Side panels + lid** | 3 mm smoked cast acrylic (laser cut) |
| **Power** | USB-C (USB-C PD power bank or official 27 W supply) |
| **Ports** | 2× micro-HDMI, 4× USB-A, Ethernet, USB-C power, 40-pin GPIO |

---

## Components

### Raspberry Pi 5 (8 GB)
<img width="1366" height="728" alt="image" src="https://github.com/user-attachments/assets/cd907e21-3133-49c2-aa19-8ade7627d165" />


The main computer. Quad-core Arm CPU, 8 GB RAM, PCIe for the SSD, and 2 × micro-HDMI outputs.
- **Why:** fast enough for KiCad, Onshape and programming. The RAM is soldered, so I chose 8 GB from the start.
- **Size:** 85 × 56 mm board
- **Price:** $309.70 (bundle)

### Freenove tower cooler
<img width="265" height="274" alt="image" src="https://github.com/user-attachments/assets/20b53615-d662-46dc-a77c-4168591b7ba7" />


Heatsink tower with copper heat pipes and **2 PWM RGB fans**: one pulls cool air in, one pushes hot air out.
- **Why:** keeps the Pi cool under heavy CAD work, so no extra case fans are needed. The RGB glows through the smoked panels.
- **Price:** $23.65

### Geekworm X1005 NVMe shield
<img width="322" height="331" alt="image" src="https://github.com/user-attachments/assets/69f8b068-be58-4d53-87a4-8ffeb9614e60" />


Connects the NVMe SSD to the Pi 5's PCIe port with a flat ribbon cable. Mounted **under** the Pi.
- **Why:** the SSD is much faster than a microSD card for booting and opening big files.
- **Supports:** M.2 2230 / 2242 / 2260 / 2280
- **Price:** $30.47

### NVMe SSD (512 GB)
<img width="323" height="323" alt="image" src="https://github.com/user-attachments/assets/7f76060d-a023-46f3-b75e-673a0b16b25c" />


GUDGA NVMe PCIe 3.0, M.2 2280, 512 GB. The main drive: the Pi boots from it.
- **Price:** $92.76

### 40-pin right-angle GPIO extension board
<img width="333" height="278" alt="image" src="https://github.com/user-attachments/assets/0cc468d8-486e-45d9-acf8-a0a5b74617a0" />


Turns the Pi's GPIO pins 90° so they come out through a slot in the right side panel.
- **Why:** keeps the GPIO usable for projects while the case is closed. The OLED and amplifier wires are soldered to it inside the case.
- **Price:** $8.15

### 0.96" OLED display
<img width="364" height="350" alt="image" src="https://github.com/user-attachments/assets/f6fed18d-65a7-4544-b1a0-56c35bdba7c8" />


128 × 64 I2C screen (SSD1306). Mounted under the lid, showing through a 23 × 12 mm window.
- **Shows:** IP address, CPU temperature, usage, time
- **Pins:** GND, VCC, SCL, SDA
- **Price:** $4.08

### MAX98357A amplifier
<img width="664" height="439" alt="image" src="https://github.com/user-attachments/assets/f73a35eb-aecf-410c-8af2-6df588e72218" />


Small I2S digital amplifier (3 W). Takes digital audio straight from the Pi and drives the speaker.
- **Mounted:** under the lid with foam tape
- **Price:** $1.93

### Speaker (2030, 4 Ω, 3 W)
<img width="315" height="277" alt="image" src="https://github.com/user-attachments/assets/5d399dab-8064-4384-8daf-d6c95b0c29b8" />


Rectangular box speaker, 20 × 30 mm. Sits in a printed pocket on the inside of the back wall, behind a grille.
- **Price:** $0.73

---



### Ports
| Side | What's there |
|---|---|
| Front | Air intake, microSD slot, power button |
| Back | 4× USB-A, Ethernet, exhaust vents, speaker grille |
| Left | 2× micro-HDMI, USB-C power |
| Right | 40-pin GPIO port |
| Top | OLED screen |


---

## Schematics 
<img width="1365" height="699" alt="image" src="https://github.com/user-attachments/assets/84c70c2a-d6f0-496d-820e-3ae3f99672be" />

## Dimensions
All sizes in **mm**. Measured from the **outside bottom-front-left corner**. The **HDMI side** is on your **right** when you face the front.

### Overall
| | Size |
|---|---|
| Outside | **100 × 72 × 93** |
| Wall height | 90 (+ 3 mm lid) |
| Floor | 100 × 72 × 3 |
| Front and back walls | 6 thick |

### Inside layers (from the bottom)
| Layer | Height |
|---|---|
| Floor | 0 → 3 |
| Floor posts | 3 → 9 (6 tall) |
| SSD board (X1005) | on the posts |
| Standoffs | between SSD board and Pi |
| Raspberry Pi 5 | bottom at about 17.6 |
| Tower cooler | about 53 above the Pi |
| OLED (under the lid) | top at 90 |

### Chassis features
| Feature | Size |
|---|---|
| Floor posts | Ø 6, 6 tall, M2.5 insert hole Ø 3.6 × 5 deep, 58 × 49 mm pattern |
| Lid bosses | 8 × 8, hanging 16 down from the top, M3 insert hole Ø 4.0 × 6 deep |
| Side-panel grooves | 3.3 wide, 1.5 from the outside edge, 3 into each wall, 1.5 into the floor |
| Air intake | 7 × 7 holes, Ø 3.5, 5 apart |
| microSD slot | 12 × 6, with an 18 × 12 × 4 finger scoop |
| Power plunger hole | Ø 5 |

### Acrylic parts (3 mm)
| Part | Size | Opening |
|---|---|---|
| Left panel | 93.7 × 88.15 | 41 × 10 (HDMI + USB-C), 9.85 from the front edge, 14.15 from the bottom |
| Right panel | 93.7 × 88.15 | 52 × 7 (GPIO), 7.85 from the front edge, 29.35 from the bottom |
| Lid | 100 × 72 | OLED window 23 × 12 + 4 × Ø 3.4 screw holes + 4 × Ø 2.2 OLED holes |

<!-- Add your drawings to docs/ -->

---


## Materials

| Part | Material | Why |
|---|---|---|
| Chassis | **MJF PA12 nylon, black** | Strong, heat-resistant, accurate |
| Side panels + lid | **3 mm smoked cast acrylic** | See-through, hides dust and scratches, laser cuts cleanly |

---

## Wiring

The OLED and amplifier wires are **soldered to the GPIO extension board** inside the case, so the side GPIO port stays free. Small plugs let the lid come off.


### OLED (I2C)
| OLED pin | Pi GPIO pin |
|---|---|
| VCC | Pin 1 (3.3 V) |
| GND | Pin 9 (GND) |
| SDA | Pin 3 (GPIO 2) |
| SCL | Pin 5 (GPIO 3) |

### Amplifier (I2S)
| MAX98357A | Pi GPIO pin |
|---|---|
| Vin | Pin 2 (5 V) |
| GND | Pin 6 (GND) |
| BCLK | Pin 12 (GPIO 18) |
| LRC | Pin 35 (GPIO 19) |
| DIN | Pin 40 (GPIO 21) |
| SD | Not connected (mixes left + right for one speaker) |

### Speaker
| Speaker | Amplifier |
|---|---|
| Red | + |
| Black | − |

### Other connections
| Part | Connects to |
|---|---|
| Tower cooler fans | Pi 5 fan connector / cooler board |
| SSD board | Pi 5 PCIe connector (flat ribbon cable) |
| GPIO extension board | Pi 5 40-pin header |

---

## Bill of materials

Full list with links: [BOM.csv](BOM.csv)

| Part | Qty | Price (USD) |
|---|---|---|
| Raspberry Pi 5, 8 GB (bundle) | 1 | 309.70 |
| Freenove tower cooler | 1 | 23.65 |
| Geekworm X1005 NVMe shield | 1 | 30.47 |
| NVMe SSD, 512 GB | 1 | 92.76 |
| microSD card, 64 GB | 1 | 7.00 |
| GPIO extension board | 1 | 8.15 |
| OLED 0.96" | 1 | 4.08 |
| MAX98357A amplifier | 1 | 1.93 |
| Speaker 2030, 4 Ω 3 W | 1 | 0.73 |
| Power supply (own power bank) | 1 | 0.00 |
| Chassis print (JLC3DP) | 1 | 29.91 |
| Acrylic panels + lid | 1 | 20.00 |
| Screws, standoffs, inserts, wires, feet, tape | — | 21.00 |
| Shipping (AliExpress + JLC3DP) | — | 16.36 |
| **Total** | | **≈ 565.74** |

---

## CAD files

**Source CAD (Onshape):** https://cad.onshape.com/documents/cd4be81c39263b6f18447365/w/f8ac6a11bc80319844636487/e/5829d82b196c4f0198bc4382


| File | Use |
|---|---|
| `cad/PiCube_full_assembly.step` | Full assembly: case + all electronics |
| `cad/chassis.step`, `cad/chassis.stl` | Chassis, for 3D printing |
| `cad/panel_left.dxf`, `cad/panel_right.dxf`, `cad/lid.dxf` | Acrylic parts, for laser cutting |

The models of the cooler, GPIO board, OLED, amplifier and speaker are **approximate**, made from standard sizes, because their makers don't publish official CAD files. The Raspberry Pi 5 model is the official one.


## Software setup

1. Flash **Raspberry Pi OS** to the microSD card and boot.
2. Copy the system to the NVMe SSD and set the Pi to boot from it.
3. Add these lines to `/boot/firmware/config.txt`:

```
dtoverlay=max98357a
dtparam=i2c_arm=on
```

- `dtoverlay=max98357a` turns on the speaker amplifier.
- `dtparam=i2c_arm=on` turns on I2C for the OLED.

4. Reboot, then check the OLED is detected (it should show at address `3c`):

```
sudo i2cdetect -y 1
```

5. Test the speaker:

```
speaker-test -c 2 -t wav
```

<img width="1315" height="728" alt="image" src="https://github.com/user-attachments/assets/7a909708-c2f3-4787-b866-4f45e321ff17" />


---

## Challenges and lessons

- **Sketch planes:** my first chassis came out lying on its side because I drew it on the wrong plane. Now I always check the "Sketch plane" box first.
- **Exact dimensions:** sketch lines only turn black when every size is set, so I type numbers instead of dragging shapes.
- **Mirror and Linear Pattern** saved a lot of time on the bosses and vent holes.
- **SD card access:** the first version put the card too deep to reach. I shortened the case from 104 to 100 mm and added a finger scoop.
- **Using official drawings:** the Raspberry Pi 5 mechanical drawing showed exactly where the SD card and power button are.
- **Reading listings carefully:** the cooler's "11 × 8 × 6 cm" on the listing was the box size, not the cooler.
- **Speaker size:** only one speaker fits in the back wall, so the build uses one speaker with the amplifier in mono.

---

## Status and next steps

- [x] Concept and parts chosen
- [x] Case designed in Onshape
- [x] Fit checked in the Onshape assembly
- [ ] Chassis print quoted (JLC3DP)
- [ ] Parts ordered
- [ ] Chassis printed
- [ ] Acrylic parts cut
- [ ] Assembled and tested
- [ ] OLED status script written

---

## Journal

See [JOURNAL.md](JOURNAL.md) for the full build log.


AI Disclosure:
During this project, I used AI to assist in writing the firmware.
