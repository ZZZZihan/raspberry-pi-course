#!/usr/bin/env python
# -*- coding: utf-8 -*-
# File              : adc.py
# Author            : orglanss <orglanss@gmail.com>
# Date              : 16.10.2017
# Last Modified Date: 20.10.2017
# Last Modified By  : orglanss <orglanss@gmail.com>

import smbus  
import time

'''pcf8591 adc 读Ain值 或输出Aout'''
class Pcf8591:
    def __init__(self, address = 0x48):
        # address:pcf8591在树莓派上的地址
        # 可用i2cdetect -y 0/1 查看
        #self.fd = wpi.wiringPiI2CSetup(address)
        self.bus = smbus.SMBus(1)
        self.addr = 0x48
        # 4个Ain的地址
        self.Ain = [0x40, 0x41, 0x42, 0x43]
        self.Aout = 0x40
    '''读取Ain0~3中任意通道上的电压值'''
    def Read(self, channel = 0):
        # 读取上一次AD转换的遗留数据，并丢弃 
        #wpi.wiringPiI2CReadReg8(self.fd, self.Ain[channel])
        self.bus.read_byte_data(self.addr,self.Ain[channel])
        data=self.bus.read_byte_data(self.addr,self.Ain[channel])
        return data/ 255.0 * 5

    '''Aout输出0~5v电压'''


if __name__ == '__main__':
    i2cdev = Pcf8591(0x48)
    print('PCF8591 TEST')
    print('[Channel 0, Channel 1, Channel 2, Channel 3]')
    while True:
        print([i2cdev.Read(0), i2cdev.Read(1),i2cdev.Read(2),i2cdev.Read(3)]) 
        time.sleep(1)
