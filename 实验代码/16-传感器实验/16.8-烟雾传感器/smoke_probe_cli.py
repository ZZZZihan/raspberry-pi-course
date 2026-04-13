#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import argparse
import time

import RPi.GPIO as GPIO


DEFAULT_CHANNELS = [4, 17]


def parse_args():
    parser = argparse.ArgumentParser(description="烟雾传感器候选 GPIO 通道监视")
    parser.add_argument(
        "--channels",
        default=",".join(str(channel) for channel in DEFAULT_CHANNELS),
        help="逗号分隔的 BCM GPIO 通道，默认监视 S02 的 GPIO4,GPIO17",
    )
    parser.add_argument("--interval", type=float, default=0.5, help="输出间隔秒数")
    parser.add_argument(
        "--pull",
        choices=["down", "up", "off"],
        default="down",
        help="输入上拉/下拉方式，旧烟雾脚本使用 down",
    )
    return parser.parse_args()


def parse_channels(value):
    channels = []
    for item in value.split(","):
        item = item.strip()
        if item:
            channels.append(int(item))
    if not channels:
        raise SystemExit("至少提供一个 GPIO 通道")
    return channels


def pull_mode(value):
    if value == "down":
        return GPIO.PUD_DOWN
    if value == "up":
        return GPIO.PUD_UP
    return GPIO.PUD_OFF


def main():
    args = parse_args()
    channels = parse_channels(args.channels)
    GPIO.setmode(GPIO.BCM)
    for channel in channels:
        GPIO.setup(channel, GPIO.IN, pull_up_down=pull_mode(args.pull))

    print("烟雾传感器监视启动，BCM 通道：%s" % ", ".join(str(c) for c in channels))
    print("观察哪一路在烟雾靠近时从 0/1 发生变化；Ctrl+C 停止。")

    try:
        while True:
            states = ["GPIO%d=%d" % (channel, GPIO.input(channel)) for channel in channels]
            print(" | ".join(states))
            time.sleep(args.interval)
    except KeyboardInterrupt:
        pass
    finally:
        GPIO.cleanup()


if __name__ == "__main__":
    main()
