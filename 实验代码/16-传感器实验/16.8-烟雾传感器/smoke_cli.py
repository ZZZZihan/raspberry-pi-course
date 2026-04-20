#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import argparse
import time

import RPi.GPIO as GPIO


def parse_args():
    parser = argparse.ArgumentParser(description="烟雾传感器实验")
    parser.add_argument("--channel", type=int, default=4, help="烟雾传感器 D0 输出接入的 BCM GPIO，S02 优先试 GPIO4")
    parser.add_argument("--interval", type=float, default=0.5, help="输出间隔秒数")
    parser.add_argument("--active-high", action="store_true", help="高电平表示检测到烟雾")
    return parser.parse_args()


def main():
    args = parse_args()
    GPIO.setmode(GPIO.BCM)
    GPIO.setup(args.channel, GPIO.IN, pull_up_down=GPIO.PUD_DOWN)

    active_value = 1 if args.active_high else 0
    print("烟雾传感器实验启动")
    print("信号引脚：BCM GPIO%d" % args.channel)
    print("报警条件：GPIO%d=%d" % (args.channel, active_value))
    print("按 Ctrl+C 停止实验")

    last_state = None
    try:
        while True:
            value = GPIO.input(args.channel)
            is_alarm = value == active_value
            state = "检测到烟雾" if is_alarm else "传感器检测中"
            if value != last_state:
                print("-" * 28)
                print("当前电平：GPIO%d=%d" % (args.channel, value))
                print("状态：%s" % state)
                last_state = value
            time.sleep(args.interval)
    except KeyboardInterrupt:
        pass
    finally:
        GPIO.cleanup()


if __name__ == "__main__":
    main()
