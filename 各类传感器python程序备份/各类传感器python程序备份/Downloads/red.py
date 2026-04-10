#!/usr/bin/python  
#-*- coding: utf-8 -*-  
import time  
import RPi.GPIO as GPIO  
import os  
  
GPIO.setmode(GPIO.BCM) #使用BCM编码方式  
#定义引脚  
GPIO_OUT = 16  
led = 16  
#设置引脚为输入和输出  
GPIO.setwarnings(False)   
#设置23针脚为输入，接到红外避障传感器模块的out引脚  
GPIO.setup(GPIO_OUT,GPIO.IN)   
GPIO.setup(led,GPIO.OUT)       
  
def warn():   #亮灯来作为有障碍物时发出的警告  
    GPIO.output(led,GPIO.HIGH)  
    time.sleep(0.5)  
    GPIO.output(led,GPIO.LOW)  
    time.sleep(0.5)  
          
while True:
    f = GPIO.input(GPIO_OUT)
    if f == 0: #当有障碍物时，传感器输出低电平，所以检测低电平
        print '有障碍'
        warn()
    else:
        print '无障碍'
GPIO.cleanup()  
