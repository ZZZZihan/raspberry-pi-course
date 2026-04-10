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
humidity1=0.0
humidity2=0.0
data1=0.0
data2=0.0
data3=0.0
while True:
    #bus.write_byte(addr,A1)
    data3=bus.read_byte_data(addr,A0)
    depth=(data3/139.0)*4.0
    
    print("水深深度: %0.2f cm  "  %depth)
    time.sleep(1)
    
    data1=bus.read_byte_data(addr,A1)
    humidity1=(data1/255.0)*100.0
    print("土壤湿度1: %0.2f   "  %humidity1)
    time.sleep(1)
    
    data2=bus.read_byte_data(addr,A2)
    humidity2=(data2/255.0)*100.0
    print("土壤湿度2: %0.2f   "  %humidity2)
    time.sleep(1)

    #print data1,data2,data3


