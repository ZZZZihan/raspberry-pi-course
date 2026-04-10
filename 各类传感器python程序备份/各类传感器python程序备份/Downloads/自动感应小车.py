#!/usr/bin/python
# -*- coding: utf-8 -*-
import RPi.GPIO as GPIO
import time
GPIO.setmode(GPIO.BCM)
GPIO.setwarnings(False)
Motor1A = 5
Motor1B = 6
Motor1E = 26 	#使能通道A

Motor2A = 13
Motor2B = 19
Motor2E = 12 	#使能通道A

movestate=1
"""
Infrared=26
Voicesensor=21
GPIO.setup(Infrared, GPIO.IN, pull_up_down=GPIO.PUD_DOWN)
GPIO.setup(Voicesensor, GPIO.IN, pull_up_down=GPIO.PUD_UP)
#print("Setting up GPIO pins")
"""
GPIO.setup(Motor1A, GPIO.OUT)
GPIO.setup(Motor1B, GPIO.OUT)
GPIO.setup(Motor1E, GPIO.OUT)
GPIO.setup(Motor2A, GPIO.OUT)
GPIO.setup(Motor2B, GPIO.OUT)
GPIO.setup(Motor2E, GPIO.OUT)

#第3号针，GPIO2
GPIO.setup(2,GPIO.OUT,initial=GPIO.LOW)
#第5号针，GPIO3
GPIO.setup(3,GPIO.IN)

#print("Warming up engines")

motorR = GPIO.PWM(Motor1E,100)
motorL = GPIO.PWM(Motor2E,100)
def checkdist():

        #发出触发信号
        GPIO.output(2,GPIO.HIGH)
        #保持10us以上（我选择15us）
        time.sleep(0.000015)
        GPIO.output(2,GPIO.LOW)
        while not GPIO.input(3):
                pass
        #发现高电平时开时计时
        t1 = time.time()
        while GPIO.input(3):
                pass
        #高电平结束停止计时
        t2 = time.time()
        #返回距离，单位为米
        return (t2-t1)*340/2

#print("Starting motors")
 
def initStart():
	motorR.start(0)
	motorL.start(0)

def checkSpeed(speed):
	print("速度检测...")
	if speed < 25:
		speed = 25
	if speed > 100:
		speed = 100
	print("速度是: "+str(speed))
	return speed

def goStraight(speed):
	speed = checkSpeed(speed)
	GPIO.output(Motor1A, GPIO.LOW)
	GPIO.output(Motor1B, GPIO.HIGH)
	motorR.ChangeDutyCycle(speed)
	print("前行速度: "+str(speed))
	#time.sleep(100)

def stop():
	print("停止")
	GPIO.output(Motor1A, False)
	GPIO.output(Motor1B, False)
	GPIO.output(Motor2A, False)
	GPIO.output(Motor2B, False)
	motorR.ChangeDutyCycle(0)
	motorL.ChangeDutyCycle(0)
	time.sleep(1)

def exitAndClean():
	print("退出并清口")
	motorR.stop()
	GPIO.cleanup()
	exit()

def cleanNoExit():
	print("清口")
	motorR.stop()
	motorL.stop()
	GPIO.cleanup()
	
def goBack(speed):
	speed = checkSpeed(speed)
	print("后退速度: "+str(speed))
	GPIO.output(Motor1A, GPIO.HIGH)
	GPIO.output(Motor1B, GPIO.LOW)
	motorR.ChangeDutyCycle(speed)

def turnRight(speed):
	speed = checkSpeed(speed)
	print("Turning right with speed: "+str(speed))
	GPIO.output(Motor2A, GPIO.LOW)
	GPIO.output(Motor2B, GPIO.HIGH)
	#goStraight(100)
	motorL.ChangeDutyCycle(speed)
	#time.sleep(3)
	#GPIO.output(Motor2A, False)
	#GPIO.output(Motor2B, False)
	

def turnLeft(speed):
	speed = checkSpeed(speed)
	print("Turning left with speed: "+str(speed))
	GPIO.output(Motor2A, GPIO.HIGH)
	GPIO.output(Motor2B, GPIO.LOW)
	#goStraight(100)
	motorL.ChangeDutyCycle(speed)
	#time.sleep(3)
	#GPIO.output(Motor2A, False)
	#GPIO.output(Motor2B, False)
	
initStart()

"""
try:
        while True:
                if movestate==1:
                        
                        if checkdist()<0.6:
                                #goStraight(30)
                                #time.sleep(0.5)
                                #stop()
                                goBack(100)
                                movestate=0
                                time.sleep(1)
                                goBack(60)
                        else:
                                if GPIO.input(Voicesensor)==0:
                                        turnLeft(100)
                                        goStraight(70)
                                else:
                                        goStraight(80)
                else:
                        if GPIO.input(Infrared)==1:
                                #stop()
                                #time.sleep(2)
                                goStraight(100)
                                movestate=1
                                goStraight(80)
                        else:
                                goBack(40)
                               
                                if GPIO.input(Voicesensor)==1:
                                        turnLeft(100)
                                        goBack(60)
                                else:
                                        goBack(60)
                              
                                
except KeyboardInterrupt:
        stop()
        GPIO.cleanup()                        

                turnRight(100)
                stop()
                turnLeft(100)
                                goStraight(100)
                time.sleep(3)
                goBack(100)
                time.sleep(3)

"""
try:
        while True:
                
                goStraight(100)
                time.sleep(3)
                goBack(100)
                time.sleep(3)
                

                
                turnRight(100)
                time.sleep(3)
                turnLeft(100) 
                time.sleep(3)
                
             
               
except KeyboardInterrupt:
        stop()
        GPIO.cleanup()        

