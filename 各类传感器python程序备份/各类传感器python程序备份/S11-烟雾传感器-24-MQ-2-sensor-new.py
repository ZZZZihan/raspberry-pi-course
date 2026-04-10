#!/usr/bin/env python
# encoding: utf-8
import RPi.GPIO as GPIO
import time
CHANNEL=24
GPIO.setmode(GPIO.BCM)
GPIO.setup(CHANNEL, GPIO.IN, pull_up_down=GPIO.PUD_DOWN)
def action(pin):
    print'检测到烟雾!'
GPIO.add_event_detect(CHANNEL, GPIO.RISING)
GPIO.add_event_callback(CHANNEL, action)
try:
    while True:
        print '传感器检测中........'
        time.sleep(0.5)
except KeyboardInterrupt:
    GPIO.cleanup()
