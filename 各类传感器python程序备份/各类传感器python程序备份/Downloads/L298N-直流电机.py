#!/usr/bin/python
#coding: utf8
#引入gpio的模块
import RPi.GPIO as GPIO
import time
#设置GPIO模式
GPIO.setmode(GPIO.BCM)

#设置in1到in4接口
IN1 = 26
IN2 = 12


#初始化接口
def init():
    GPIO.setup(IN1,GPIO.OUT)
    GPIO.setup(IN2,GPIO.OUT)
    print("初始化---") 


#前进的代码
def qianjin(sleep_time):
    GPIO.output(IN1,GPIO.HIGH)
    GPIO.output(IN2,GPIO.LOW)
    print("正在前进---") 
    time.sleep(sleep_time)
    
  

#后退
def cabk(sleep_time):
    GPIO.output(IN1,GPIO.LOW)
    GPIO.output(IN2,GPIO.HIGH)
    print("正在后退---") 
    time.sleep(sleep_time)
    

#右转
def right(sleep_time):
    GPIO.output(IN1,GPIO.HIGH)
    GPIO.output(IN2,GPIO.LOW)

    time.sleep(sleep_time)
    GPIO.cleanup()
def stop():
    GPIO.output(IN1,0)
    GPIO.output(IN2,0)
    time.sleep(3)
    print("停止！") 
  
init()


qianjin(1)
stop()
cabk(1)
stop()

GPIO.cleanup()
#调用初始化方法初始化接口

#调用后退方法，并且10秒后停止
