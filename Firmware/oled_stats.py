#!/usr/bin/env python3
"""
PiCube OLED status screen.
Shows the IP address, CPU temperature, CPU use, RAM use and SSD use on the
0.96" SSD1306 OLED (I2C address 0x3C), refreshing every 2 seconds.

Setup (once):
    sudo raspi-config  -> Interface Options -> I2C -> Enable
    sudo apt install -y python3-pip python3-psutil
    pip3 install --break-system-packages luma.oled

Run:
    python3 oled_stats.py
"""
import socket
import time

import psutil
from luma.core.interface.serial import i2c
from luma.core.render import canvas
from luma.oled.device import ssd1306

device = ssd1306(i2c(port=1, address=0x3C), width=128, height=64)


def ip_address():
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("10.255.255.255", 1))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except OSError:
        return "no network"


def cpu_temp():
    try:
        with open("/sys/class/thermal/thermal_zone0/temp") as f:
            return int(f.read()) / 1000
    except OSError:
        return 0.0


while True:
    ram = psutil.virtual_memory()
    disk = psutil.disk_usage("/")
    with canvas(device) as draw:
        draw.text((0, 0), "PiCube", fill="white")
        draw.text((0, 14), f"IP  {ip_address()}", fill="white")
        draw.text((0, 26), f"CPU {psutil.cpu_percent():4.0f}%  {cpu_temp():4.1f}C", fill="white")
        draw.text((0, 38), f"RAM {ram.percent:4.0f}%", fill="white")
        draw.text((0, 50), f"SSD {disk.percent:4.0f}%", fill="white")
    time.sleep(2)
