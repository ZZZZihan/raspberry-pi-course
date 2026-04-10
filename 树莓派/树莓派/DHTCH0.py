# -*- coding: utf-8 -*- 
import RPi.GPIO as GPIO
import time
import Adafruit_DHT
# sensor = Adafruit_DHT.DHT22
Ture=1
sensor = sensor = Adafruit_DHT.DHT11

# A = 29
# B = 31
# C = 33
# D = 35
# E = 37   #GPIO25 为控制端
GPIO.setmode(GPIO.BOARD)
GPIO.setwarnings(False) 
GPIO.setup(29, GPIO.OUT)
GPIO.setup(31, GPIO.OUT)
GPIO.setup(33, GPIO.OUT)
GPIO.setup(35, GPIO.OUT)
GPIO.setup(37, GPIO.OUT)
pin = 20  #GPIO4,是板子的7脚


def select(D,C,B,A):
    GPIO.output(29,A)
    GPIO.output(31,B)
    GPIO.output(33,C)
    GPIO.output(35,D)
    time.sleep(0.5)
    return
    
while Ture:
  time.sleep(1)
  select(1,0,1,1)
  time.sleep(0.3)
  humidity, temperature = Adafruit_DHT.read_retry(sensor, pin)
  t0 = temperature
  h0 = humidity
  print '第0点 ',t0,h0
