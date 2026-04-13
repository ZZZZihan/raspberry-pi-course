#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import argparse
import statistics
import time

import RPi.GPIO as GPIO


SPEED_OF_SOUND = 340.0
MIN_DISTANCE_CM = 2.0
MAX_DISTANCE_CM = 400.0


def measure_once(trig_pin, echo_pin, timeout):
    GPIO.output(trig_pin, GPIO.HIGH)
    time.sleep(0.000015)
    GPIO.output(trig_pin, GPIO.LOW)

    wait_start = time.time()
    while not GPIO.input(echo_pin):
        if time.time() - wait_start > timeout:
            return None

    pulse_start = time.time()
    while GPIO.input(echo_pin):
        if time.time() - pulse_start > timeout:
            return None

    pulse_seconds = time.time() - pulse_start
    distance_cm = pulse_seconds * SPEED_OF_SOUND / 2 * 100
    if distance_cm < MIN_DISTANCE_CM or distance_cm > MAX_DISTANCE_CM:
        return None
    return distance_cm


def measure_median(trig_pin, echo_pin, samples, delay, timeout):
    values = []
    for _ in range(samples):
        distance_cm = measure_once(trig_pin, echo_pin, timeout)
        if distance_cm is not None:
            values.append(distance_cm)
        time.sleep(delay)
    if not values:
        return None
    return statistics.median(values)


def parse_args():
    parser = argparse.ArgumentParser(description="S02 接口超声波测距测试")
    parser.add_argument("--trig", type=int, default=17, help="TRIG BCM GPIO，S02 默认 GPIO17/IO0")
    parser.add_argument("--echo", type=int, default=4, help="ECHO BCM GPIO，S02 默认 GPIO4/IO7")
    parser.add_argument("--samples", type=int, default=5, help="每次输出取样次数")
    parser.add_argument("--delay", type=float, default=0.05, help="单次取样间隔秒数")
    parser.add_argument("--interval", type=float, default=0.5, help="输出间隔秒数")
    parser.add_argument("--timeout", type=float, default=0.04, help="等待回波超时时间秒数")
    return parser.parse_args()


def main():
    args = parse_args()
    GPIO.setmode(GPIO.BCM)
    GPIO.setup(args.trig, GPIO.OUT, initial=GPIO.LOW)
    GPIO.setup(args.echo, GPIO.IN)

    print("S02 超声波测距启动：TRIG=GPIO%d, ECHO=GPIO%d" % (args.trig, args.echo))
    time.sleep(1)

    try:
        while True:
            distance_cm = measure_median(
                args.trig,
                args.echo,
                args.samples,
                args.delay,
                args.timeout,
            )
            if distance_cm is None:
                print("探测距离: 超时 / 超量程")
            else:
                print("探测距离: %.1f cm" % distance_cm)
            time.sleep(args.interval)
    except KeyboardInterrupt:
        pass
    finally:
        GPIO.cleanup()


if __name__ == "__main__":
    main()
