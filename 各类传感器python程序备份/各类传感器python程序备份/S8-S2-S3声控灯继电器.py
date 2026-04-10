#!/usr/bin/python
# -*- coding:utf-8 -*-
import RPi.GPIO as GPIO
import time


Relay_Ch1 = 27 
Relay_Ch2 = 22

SENSOR = 4

GPIO.setwarnings(False)
GPIO.setmode(GPIO.BCM)

GPIO.setup(SENSOR, GPIO.IN, pull_up_down=GPIO.PUD_UP)
GPIO.setup(Relay_Ch1,GPIO.OUT,initial=GPIO.HIGH)
#GPIO.setup(Relay_Ch2,GPIO.OUT)

"""
GPIO.output(Relay_Ch1,0)
print("low 开")
#print("Setup The Relay Module is [success]")
time.sleep(5)
GPIO.output(Relay_Ch1,1)
print("hign 闭")
time.sleep(10)
#GPIO.cleanup()
"""
try:
    while True:
        if (GPIO.input(SENSOR) == 1):
            #Control the Channel 1
            GPIO.output(Relay_Ch1,GPIO.LOW)
            print("Channel 1:开！")
            time.sleep(5)
        else:
            GPIO.output(Relay_Ch1,GPIO.HIGH)
            print("Channel 1:闭!")
            
        
        """
        time.sleep(5)
        GPIO.output(Relay_Ch2,GPIO.LOW)
        print("Channel 2:开!\n")
        time.sleep(5)        
        #Control the Channel 2
        GPIO.output(Relay_Ch2,GPIO.HIGH)
        print("Channel 2:闭!")
        time.sleep(5)  


        
        """

except KeyboardInterrupt:
    print("except")
    GPIO.cleanup()

