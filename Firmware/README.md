# PiCube firmware

Everything that runs on the PiCube itself: boot settings, the OLED status screen and a one-command setup.

| File | What it does |
|---|---|
| `setup.sh` | Sets up a fresh Raspberry Pi OS install in one go |
| `config.txt.snippet` | Boot settings: speaker amp, I2C, NVMe, fan curve |
| `oled_stats.py` | Shows IP, CPU temperature and usage, RAM and SSD use on the OLED |
| `picube-oled.service` | Starts the OLED screen automatically at boot |

## 1. Install Raspberry Pi OS
Flash **Raspberry Pi OS (64-bit)** to the microSD card with **Raspberry Pi Imager** and boot the PiCube.

## 2. Run the setup
Copy this `firmware` folder to the Pi, then:

```
cd firmware
sudo bash setup.sh
sudo reboot
```

The script:
1. updates the bootloader (needed to boot from NVMe),
2. adds the PiCube settings to `/boot/firmware/config.txt` (and saves a backup first),
3. installs the OLED libraries,
4. installs the OLED screen as a service that starts at boot.

## 3. Move the system to the NVMe SSD
1. Open **Accessories → SD Card Copier**, copy the microSD card to the NVMe SSD.
2. Run `sudo raspi-config` → **Advanced Options → Boot Order → NVMe/USB Boot**.
3. Shut down, remove the microSD card and power on. The PiCube now boots from the SSD.

## 4. Check everything works
| Test | Command | Expected result |
|---|---|---|
| OLED found | `sudo i2cdetect -y 1` | `3c` in the grid |
| SSD found | `lsblk` | `nvme0n1` listed |
| Speaker | `speaker-test -c 2 -t wav` | Voice from the speaker |
| Temperature | `vcgencmd measure_temp` | Under about 60 °C under load |
| OLED service | `systemctl status picube-oled` | `active (running)` |

## Notes
- **PCIe speed:** the settings use the safe **Gen 2** speed. For more SSD speed, change `pciex1_gen=2` to `pciex1_gen=3` in `config.txt`, and change it back if the SSD becomes unstable.
- **Cooler lights:** if the Freenove cooler's RGB lighting needs its own software, install it from Freenove's instructions.
- These files have been checked for errors but not yet run on the finished PiCube.
