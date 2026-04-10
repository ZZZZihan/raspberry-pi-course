#!/usr/bin/python
import sys
import RPi.GPIO as GPIO
GPIO.setwarnings(False)
GPIO.setmode(GPIO.BCM)
pin1 = 27 # GPIO PIN 17
pin2 = 22
ctl =1#Argument 1 for ON/OFF
GPIO.setup(pin1, GPIO.OUT)
GPIO.setup(pin2, GPIO.OUT)
if (int(ctl) == 1):
  GPIO.output(pin1,GPIO.HIGH)
  GPIO.output(pin2,GPIO.HIGH)

if (int(ctl) == 0):
  GPIO.output(pin1, GPIO.LOW)
  GPIO.output(pin2, GPIO.LOW)


GPIO.cleanup()   
