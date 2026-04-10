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
GPIO_OUT = 23


print "开始红外检测"


# Set pins as output and input
GPIO.setup(GPIO_IN,  GPIO.IN)
GPIO.setup(GPIO_OUT, GPIO.OUT)


while True:
        inValue = GPIO.input(GPIO_IN)
        if inValue != 0:
                print("有人来了")

                GPIO.output(GPIO_OUT,True)
                time.sleep(0.5)
        else:
                print("无人")
                GPIO.output(GPIO_OUT,False)
                time.sleep(0.5)
        time.sleep(1)
# Reset GPIO settings
GPIO.cleanup()
