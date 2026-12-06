#!/usr/bin/env bash
# PiCube setup: run once on the Raspberry Pi with:  sudo bash setup.sh
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
CONFIG=/boot/firmware/config.txt

echo "1/5  Updating the bootloader (needed for NVMe boot)..."
rpi-eeprom-update -a || true

echo "2/5  Adding PiCube settings to $CONFIG ..."
cp "$CONFIG" "$CONFIG.bak.$(date +%s)"
while IFS= read -r line; do
  [[ -z "$line" || "$line" == \#* ]] && continue
  grep -qxF "$line" "$CONFIG" || echo "$line" >> "$CONFIG"
done < "$HERE/config.txt.snippet"

echo "3/5  Installing packages for the OLED..."
apt-get update
apt-get install -y python3-pip python3-psutil i2c-tools
pip3 install --break-system-packages luma.oled

echo "4/5  Installing the OLED status service..."
mkdir -p /opt/picube
cp "$HERE/oled_stats.py" /opt/picube/oled_stats.py
cp "$HERE/picube-oled.service" /etc/systemd/system/picube-oled.service
systemctl daemon-reload
systemctl enable picube-oled.service

echo "5/5  Done. Reboot now with:  sudo reboot"
echo "After the reboot, the OLED should show the IP address and temperatures."
