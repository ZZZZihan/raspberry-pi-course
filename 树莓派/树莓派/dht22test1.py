# -*- coding: utf-8 -*- 
import RPi.GPIO as GPIO
import time
import Adafruit_DHT
# sensor = Adafruit_DHT.DHT22
Ture=1
sensor = sensor = Adafruit_DHT.DHT11
"""
A = 29
B = 31
C = 33
D = 35
"""
# E = 37   #GPIO25 为控制端
GPIO.setmode(GPIO.BOARD)
GPIO.setwarnings(False) 
GPIO.setup(29, GPIO.OUT)
GPIO.setup(31, GPIO.OUT)
GPIO.setup(33, GPIO.OUT)
GPIO.setup(35, GPIO.OUT)
GPIO.setup(37, GPIO.OUT)
pin = 4  #GPIO4,是板子的7脚
pins=[4,4,4,4,4,4,4,4,
      4,4,4,4,4,4,4,4]

def select(D,C,B,A):
    GPIO.output(29,A)
    GPIO.output(31,B)
    GPIO.output(33,C)
    GPIO.output(35,D)
    time.sleep(0.5)
    return
def dht(pin):
    humidity, temperature = Adafruit_DHT.read_retry(Adafruit_DHT.DHT11, pin)
    t = temperature
    #h = float(humidity)
    h = humidity
    return t,h
    
while Ture:
    select(1,0,1,1)
    t,h=dht(pin)
    print ('第1,1,1,1点 ',t,h)    
    time.sleep(0.2)
    print ('------------------------------')
'''
    select(0,0,0,1)
    t,h=dht(pin)
    print ('第0,0,0,1点 ',t,h)    
    time.sleep(0.2)
    print ('------------------------------')

    select(0,0,1,0)
    t,h=dht(pin)
    print ('第0,0,1,0点 ',t,h)    
    time.sleep(0.2)
    print ('------------------------------')

    select(0,0,1,1)
    t,h=dht(pin)
    print ('第0,0,1,1点 ',t,h)    
    time.sleep(0.2)
    print ('------------------------------')
'''
