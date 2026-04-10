#!/usr/bin/env python
# -*- coding: utf-8 -*-
# File              : ms1100.py
# Author            : orglanss <orglanss@gmail.com>
# Date              : 20.10.2017
# Last Modified Date: 20.10.2017
# Last Modified By  : orglanss <orglanss@gmail.com>

import adcnew
import math
import time

'''ADC在树莓派上的I2C地址'''
address = 0x48
i2cdev = adcnew.Pcf8591(address)

def msp1100(channel):
    '''返回MS1100的所有测量结果'''
    vout = i2cdev.Read(channel)
    logFormaldehyde = (-2.631) + 1.528 * (vout) + (- 0.125) * vout * vout
    logFormaldehyde1 = (-1.095) + 0.627* (vout) 
    logToluene = (-7.071) + 2.852 * vout + (-0.210) * vout * vout
    logToluene1 = (-3.478) + 1.104* vout
    return [1.23*math.pow(10, logFormaldehyde), 1.23*math.pow(10, logToluene),1.23*math.pow(10, logFormaldehyde1), 1.23*math.pow(10, logToluene1)]

'''返回甲醛浓度'''
def formaldehyde(channel = 1):
    '''channel 为Aout接在ADC上的通道'''
    return msp1100(channel)[0]

'''返回苯浓度'''
def toluene(channel = 1):
    '''channel 为Aout接在ADC上的通道'''
    return msp1100(channel)[1]

print (u'MS1100 TEST') 
print (u'[甲醛，苯]')
while (True):
    print("formulation1---")
    print (formaldehyde(), toluene())
    print("formulation2---------")
    print (formaldehyde1(), toluene1())
    time.sleep(1)
        
