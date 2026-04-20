#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import argparse
import time

import RPi.GPIO as GPIO


def log(message):
    print("%s %s" % (time.strftime("[%Y-%m-%d %H:%M:%S]"), message), flush=True)


def parse_args():
    parser = argparse.ArgumentParser(description="16.4 火焰传感器实验")
    parser.add_argument(
        "--channels",
        type=int,
        nargs="+",
        default=[13, 19],
        help="要监测的 BCM GPIO 列表，S06 默认同时看 GPIO13 和 GPIO19",
    )
    parser.add_argument(
        "--channel",
        type=int,
        default=None,
        help="兼容旧参数：仅监测一个 BCM GPIO",
    )
    parser.add_argument(
        "--interval",
        type=float,
        default=0.3,
        help="轮询输出间隔秒数",
    )
    parser.add_argument(
        "--active-low",
        action="store_true",
        help="低电平表示检测到火焰；若默认逻辑相反可加此参数",
    )
    return parser.parse_args()


def main():
    args = parse_args()
    channels = [args.channel] if args.channel is not None else args.channels
    GPIO.setmode(GPIO.BCM)
    for channel in channels:
        GPIO.setup(channel, GPIO.IN, pull_up_down=GPIO.PUD_DOWN)

    active_value = 0 if args.active_low else 1
    log("16.4 火焰传感器实验启动")
    log("S06 监测信号脚：%s" % ", ".join("BCM GPIO%d" % channel for channel in channels))
    log("判定逻辑：任一 GPIO=%d 视为检测到火焰" % active_value)
    log("按 Ctrl+C 停止实验")

    try:
        while True:
            values = {channel: GPIO.input(channel) for channel in channels}
            is_alarm = any(value == active_value for value in values.values())
            state = "检测到火焰，立即远离并处理火源" if is_alarm else "安全 / 未检测到火焰"
            log("-" * 32)
            log(
                "当前电平：%s"
                % "  ".join("GPIO%d=%d" % (channel, values[channel]) for channel in channels)
            )
            log("状态：%s" % state)
            if is_alarm:
                log("报警：检测到火焰\a")
            time.sleep(args.interval)
    except KeyboardInterrupt:
        pass
    finally:
        GPIO.cleanup()


if __name__ == "__main__":
    main()
