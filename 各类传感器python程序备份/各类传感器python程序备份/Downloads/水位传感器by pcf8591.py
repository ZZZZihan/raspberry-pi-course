# -*- coding: utf-8 -*-
#import RPi.GPIO as GPIO  
import time  
import smbus  
bus = smbus.SMBus(1)  
addr = 0x48
A0=0x40
A1=0x41
A2=0x42
A3=0x43
depth=0.0
while True:
    #bus.write_byte(addr,A1)
    data=bus.read_byte_data(addr,A0)
    print data
    #data = bus.read_i2c_block_data(addr,0x91)
    depth=(data/139.0)*4.0
    print depth
    print("depth: %0.2f cm  "  %depth)
    time.sleep(1)
