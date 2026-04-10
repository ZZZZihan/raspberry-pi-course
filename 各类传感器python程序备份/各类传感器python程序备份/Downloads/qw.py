#!/usr/bin/python  
#-*- coding: utf-8 -*-  
import time  
import RPi.GPIO as GPIO  

  
GPIO.setmode(GPIO.BCM) #使用BCM编码方式  
#定义引脚  
GPIO_OUT = 16  
led = 16   
#设置16针脚为输入，接到红外避障传感器模块的out引脚  
GPIO.setup(GPIO_OUT,GPIO.IN)   
GPIO.setup(GPIO_OUT,GPIO.OUT)       
  

          
while True:
    time.sleep(0.2)     
    if GPIO.input(GPIO_OUT)==1:  # 当有障碍物时，传感器输出低电平，所以检测低电平  
      print'fff'
