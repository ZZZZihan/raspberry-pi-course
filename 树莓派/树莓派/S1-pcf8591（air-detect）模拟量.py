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
jiaquan=0.0
humidity1=0.0
humidity2=0.0
data1=0.0
data2=0.0
data3=0.0
while True:
    #bus.write_byte(addr,A1)
    data3=bus.read_byte_data(addr,A0)
    print(data3)
    jiaquan=2.71828**((data3-1)/0.9)-2
    depth=(data3/255)*100
    
    print("air: %0.2f ppm  "  %jiaquan)
    time.sleep(1)
    


    #print data1,data2,data3


