# Raspberry Pi (and Jetson) setup

The brain runs Raspberry Pi OS (64-bit) or Ubuntu. A Jetson uses JetPack; the Python steps are the same.

## 1. Install the library

```bash
sudo apt update && sudo apt install -y python3-venv python3-opencv git
git clone https://github.com/kienbh/Soccer_Robot.git && cd Soccer_Robot
python3 -m venv --system-site-packages .venv && source .venv/bin/activate
pip install -e "./host[gamepad]"          # pyserial, numpy, pygame
sudo usermod -aG dialout $USER          # serial port access, then log out and in
```

## 2. Connect to the microcontroller

**USB (any board):** plug it in, then `ls /dev/ttyUSB* /dev/ttyACM*`.

**GPIO header UART (3.3 V boards: STM32 shield, ESP32):**

| Pi pin | Signal | MCU |
|---|---|---|
| 8 (GPIO14) | TXD | RX |
| 10 (GPIO15) | RXD | TX |
| 6 | GND | GND |

On a **Raspberry Pi 5** the header UART is off by default (`/dev/ttyAMA0` is missing):

```bash
sudo cp /boot/firmware/config.txt /boot/firmware/config.txt.bak
echo 'dtparam=uart0=on' | sudo tee -a /boot/firmware/config.txt
sudo reboot
ls -l /dev/ttyAMA0 && pinctrl get 14,15   # GPIO14 = TXD0, GPIO15 = RXD0
```

Pi 5 notes, learned the hard way:

* use `dtparam=uart0=on`, not `enable_uart=1` (a Pi 4 idiom that can move the console onto the header);
* `dtoverlay=disable-bt` is **not** needed on a Pi 5;
* use `/dev/ttyAMA0`, not `/dev/serial0` (on a Pi 5 that points to the 3-pin debug connector).

On a **Pi 4**, run `sudo raspi-config` → Interface Options → Serial Port → login shell *No*, hardware *Yes*.

## 3. Test

```bash
python host/examples/hello_robot.py /dev/ttyAMA0      # wheels off the floor!
python -m soccerbot.teleop --port /dev/ttyAMA0         # gamepad driving
python host/examples/chase_ball.py --port /dev/ttyAMA0 --show
```

## 4. Keep it cool

A Pi 5 without a heatsink reached **84.5 °C and throttled** in the team's tests. Fit the official
Active Cooler (or a heatsink + fan) before running vision. A warm header connector is heat from the
SoC; a hot *wire* means too much current – find out which.

## 5. Start on boot (optional)

```ini
# /etc/systemd/system/soccerbot.service
[Unit]
Description=Soccer Robot teleop
After=multi-user.target

[Service]
User=pi
WorkingDirectory=/home/pi/Soccer_Robot
ExecStart=/home/pi/Soccer_Robot/.venv/bin/python -m soccerbot.teleop --port /dev/ttyAMA0
Restart=on-failure

[Install]
WantedBy=multi-user.target
```

`sudo systemctl enable --now soccerbot` (change `pi` to your user name).
