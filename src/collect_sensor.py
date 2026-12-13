"""Raspberry Pi side: read FC-28 digital output and log to CSV.

Wiring BCM:
  sensor VCC -> 3V3 pin 1
  sensor GND -> GND pin 6
  sensor DO  -> GPIO17 pin 11
  buzzer I/O -> GPIO27 pin 13, active low
  button I/O -> GPIO22 pin 15
"""
import argparse
import csv
import time
from datetime import datetime
from pathlib import Path

from config import DATA_RAW

OUT = DATA_RAW / "pi_collected.csv"
HEADERS = ["timestamp", "soil_digital", "button_pressed"]


def init_pins():
    from gpiozero import Button, OutputDevice
    sensor = Button(17, pull_up=False)
    button = Button(22, pull_up=True)
    buzzer = OutputDevice(27, active_high=False)
    return sensor, button, buzzer


def log_row(writer, sensor, button, buzzer, dry_level: int) -> None:
    # state 0 = dry, 1 = wet after calibration
    state = 1 if sensor.is_pressed else 0
    pressed = 1 if button.is_pressed else 0
    writer.writerow([datetime.now().isoformat(timespec="seconds"), state, pressed])
    if state == dry_level:
        buzzer.on()
        time.sleep(0.2)
        buzzer.off()


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--interval-min", type=int, default=30)
    parser.add_argument("--once", action="store_true")
    parser.add_argument("--dry-level", type=int, default=0,
                        help="DO level treated as dry, 0 or 1 after calibration")
    args = parser.parse_args()

    sensor, button, buzzer = init_pins()
    new_file = not OUT.exists()
    with open(OUT, "a", newline="") as f:
        writer = csv.writer(f)
        if new_file:
            writer.writerow(HEADERS)
        while True:
            log_row(writer, sensor, button, buzzer, args.dry_level)
            f.flush()
            if args.once:
                break
            time.sleep(args.interval_min * 60)


if __name__ == "__main__":
    main()
