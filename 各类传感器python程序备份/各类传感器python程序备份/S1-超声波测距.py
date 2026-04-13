#! /usr/bin/python
# -*- coding:utf-8 -*-

import RPi.GPIO as GPIO
import time
from statistics import median

TRIG_PIN = 2
ECHO_PIN = 3
SPEED_OF_SOUND = 340.0
MIN_DISTANCE_CM = 2.0
MAX_DISTANCE_CM = 400.0
SAMPLE_COUNT = 5
SAMPLE_DELAY = 0.05
WAIT_TIMEOUT = 0.03


def measure_once():
        # 发出触发信号
        GPIO.output(TRIG_PIN, GPIO.HIGH)
        time.sleep(0.000015)
        GPIO.output(TRIG_PIN, GPIO.LOW)

        start_wait = time.time()
        while not GPIO.input(ECHO_PIN):
                if time.time() - start_wait > WAIT_TIMEOUT:
                        return None

        t1 = time.time()
        while GPIO.input(ECHO_PIN):
                if time.time() - t1 > WAIT_TIMEOUT:
                        return None

        t2 = time.time()
        distance_cm = (t2 - t1) * SPEED_OF_SOUND / 2 * 100
        if distance_cm < MIN_DISTANCE_CM or distance_cm > MAX_DISTANCE_CM:
                return None
        return distance_cm


def checkdist():
        samples = []
        for _ in range(SAMPLE_COUNT):
                distance_cm = measure_once()
                if distance_cm is not None:
                        samples.append(distance_cm)
                time.sleep(SAMPLE_DELAY)

        if not samples:
                return None
        return median(samples)


GPIO.setmode(GPIO.BCM)
#第3号针，GPIO2
GPIO.setup(TRIG_PIN, GPIO.OUT, initial=GPIO.LOW)
#第5号针，GPIO3
GPIO.setup(ECHO_PIN, GPIO.IN)

time.sleep(2)
try:
        while True:
                distance_cm = checkdist()
                if distance_cm is None:
                        print('探测距离: 超时 / 超量程')
                else:
                        print('探测距离: %0.1f cm' % distance_cm)
                time.sleep(0.5)
except KeyboardInterrupt:
        pass
finally:
        GPIO.cleanup()
