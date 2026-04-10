#!/usr/bin/python
# Author : CodeLive
# Date   : 09/03/2014
#encoding:utf-8

# Import required Python libraries
import time
import RPi.GPIO as GPIO


GPIO.setmode(GPIO.BCM)


# Define GPIO to use on Pi
GPIO_IN  = 16
GPIO_OUT = 4



GPIO.setup(GPIO_IN,  GPIO.IN)
GPIO.setup(GPIO_OUT, GPIO.OUT)
GPIO.output(GPIO_OUT,1)
#time.sleep(0.05)
GPIO.output(GPIO_OUT,1)

GPIO.output(GPIO_OUT,1)
#time.sleep(0.05)
#GPIO.output(GPIO_OUT,0)

GPIO.cleanup()
