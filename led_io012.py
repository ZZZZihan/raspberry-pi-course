#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import time

import RPi.GPIO as GPIO


# 扩展板丝印 IO0 / IO1 / IO2 对应 wiringPi 0 / 1 / 2
# 在树莓派 BCM 编号中分别是 GPIO17 / GPIO18 / GPIO27
LED_PINS = [17, 18, 27]


def setup():
    GPIO.setwarnings(False)
    GPIO.setmode(GPIO.BCM)
    for pin in LED_PINS:
        GPIO.setup(pin, GPIO.OUT)
        GPIO.output(pin, GPIO.LOW)


def blink_all(times=3, interval=0.3):
    for _ in range(times):
        for pin in LED_PINS:
            GPIO.output(pin, GPIO.HIGH)
        time.sleep(interval)
        for pin in LED_PINS:
            GPIO.output(pin, GPIO.LOW)
        time.sleep(interval)


def running_light(interval=0.2):
    while True:
        for pin in LED_PINS:
            for other in LED_PINS:
                GPIO.output(other, GPIO.LOW)
            GPIO.output(pin, GPIO.HIGH)
            time.sleep(interval)


def main():
    setup()
    print("LED 实验开始：IO0 / IO1 / IO2 -> GPIO17 / GPIO18 / GPIO27")
    print("按 Ctrl+C 结束实验")
    blink_all()
    running_light()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        pass
    finally:
        for pin in LED_PINS:
            GPIO.output(pin, GPIO.LOW)
        GPIO.cleanup()
