#!/usr/bin/env python
# encoding: utf-8

import RPi.GPIO
import time

# B-GPIO口
pina = 21

# A-GPIO口
pinb= 20

# 当前LED灯的开关状态
flg = False

RPi.GPIO.setmode(RPi.GPIO.BCM)

# 指定GPIO4（声音感应器的OUT口连接的GPIO口）的模式为输入模式
# 默认拉高到高电平，低电平表示OUT口有输出
RPi.GPIO.setup(pina, RPi.GPIO.IN, pull_up_down=RPi.GPIO.PUD_DOWN)
RPi.GPIO.setup(pinb, RPi.GPIO.IN, pull_up_down=RPi.GPIO.PUD_DOWN)
# 指定GPIO17（LED长针连接的GPIO针脚）的模式为输出模式
#RPi.GPIO.setup(LED, RPi.GPIO.OUT)
print("------开始空气质量检测-------")
def airdegree(PINA,PINB):
        degree=""
        if ((RPi.GPIO.input(PINA) == 0) and (RPi.GPIO.input(PINB) == 0 )):
            #print("检测到空气等级1级--优") 
            time.sleep(3)
            degree="优"

        elif ((RPi.GPIO.input(PINA) == 0) and (RPi.GPIO.input(PINB) == 1 )):
            #print("检测到空气等级2级--良")
            time.sleep(3)
            degree="良"

        elif ((RPi.GPIO.input(PINA) == 1) and (RPi.GPIO.input(PINB) == 0 )):
            #print("检测到空气等级3级--中") 
            time.sleep(3)
            degree="中"

        elif ((RPi.GPIO.input(PINA) == 1) and (RPi.GPIO.input(PINB) == 1 )):
            #print("检测到空气等级4级--差") 
            time.sleep(3)
            degree="差"

        else:
            #print("检测中......")
            #print(RPi.GPIO.input(PINA))
            #print(RPi.GPIO.input(PINB))
            time.sleep(3)
            degree="检测中"
        return degree
try:
    while True:
        print(airdegree(pina,pinb))


except KeyboardInterrupt:
    pass

RPi.GPIO.cleanup()
