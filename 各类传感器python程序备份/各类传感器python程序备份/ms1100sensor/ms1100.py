#!/usr/bin/env python
# -*- coding: utf-8 -*-
# File              : ms1100.py
# Author            : orglanss <orglanss@gmail.com>
# Date              : 20.10.2017
# Last Modified Date: 20.10.2017
# Last Modified By  : orglanss <orglanss@gmail.com>

import adc
import math
import time

'''ADC在树莓派上的I2C地址'''
address = 0x48
i2cdev = adc.Pcf8591(address)

def msp1100(channel):
    '''返回MS1100的所有测量结果'''
    vout = i2cdev.Read(channel)
    logFormaldehyde = (-2.631) + 1.528 * (vout) + (- 0.125) * vout * vout 
    logToluene = (-7.071) + 2.852 * vout + (-0.210) * vout * vout
    return [math.pow(10, logFormaldehyde), math.pow(10, logToluene)]

'''返回甲醛浓度'''
def formaldehyde(channel = 2):
    '''channel 为Aout接在ADC上的通道'''
    return msp1100(channel)[0]

'''返回苯浓度'''
def toluene(channel = 2):
    '''channel 为Aout接在ADC上的通道'''
    return msp1100(channel)[1]

if __name__=='__main__':
    print (u'MS1100 TEST') 
    print (u'[甲醛，苯]')
    while (True):
        print ([formaldehyde(), toluene()])
        time.sleep(1)
        
