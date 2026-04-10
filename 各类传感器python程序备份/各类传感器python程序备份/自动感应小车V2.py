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

FrontTrig=2
FrontEcho=3
BackTrig=20
BackEcho=21
LeftTrig=4
LeftEcho=17
RightTrig=18
RightEcho=23

#Infrared=26
#Voicesensor=21
#GPIO.setup(Infrared, GPIO.IN, pull_up_down=GPIO.PUD_DOWN)
#GPIO.setup(Voicesensor, GPIO.IN, pull_up_down=GPIO.PUD_UP)
#print("Setting up GPIO pins")
GPIO.setup(Motor1A, GPIO.OUT)
GPIO.setup(Motor1B, GPIO.OUT)
GPIO.setup(Motor1E, GPIO.OUT)
GPIO.setup(Motor2A, GPIO.OUT)
GPIO.setup(Motor2B, GPIO.OUT)
GPIO.setup(Motor2E, GPIO.OUT)

FrontTrig=2
FrontEcho=3
BackTrig=20
BackEcho=21
LeftTrig=4
LeftEcho=17
RightTrig=18
RightEcho=23

GPIO.setup(FrontTrig,GPIO.OUT,initial=GPIO.LOW)
GPIO.setup(FrontEcho,GPIO.IN)
GPIO.setup(BackTrig,GPIO.OUT,initial=GPIO.LOW)
GPIO.setup(BackEcho,GPIO.IN)
GPIO.setup(LeftTrig,GPIO.OUT,initial=GPIO.LOW)
GPIO.setup(LeftEcho,GPIO.IN)
GPIO.setup(RightTrig,GPIO.OUT,initial=GPIO.LOW)
GPIO.setup(RightEcho,GPIO.IN)


#print("Warming up engines")

motorR = GPIO.PWM(Motor1E,100)
motorL = GPIO.PWM(Motor2E,100)


def checkdist(trigpin,echopin):

        #发出触发信号
        GPIO.output(trigpin,GPIO.HIGH)
        #保持10us以上（我选择15us）
        time.sleep(0.000015)
        GPIO.output(trigpin,GPIO.LOW)
        while not GPIO.input(echopin):
                pass
        #发现高电平时开时计时
        t1 = time.time()
        while GPIO.input(echopin):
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
	GPIO.output(Motor1A, GPIO.HIGH)
	GPIO.output(Motor1B, GPIO.LOW)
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
	GPIO.output(Motor1A, GPIO.LOW)
	GPIO.output(Motor1B, GPIO.HIGH)
	motorR.ChangeDutyCycle(speed)

def turnRight(speed):
	speed = checkSpeed(speed)
	print("Turning right with speed: "+str(speed))
	GPIO.output(Motor2A, GPIO.HIGH)
	GPIO.output(Motor2B, GPIO.LOW)
	goStraight(100)
	motorL.ChangeDutyCycle(speed)
	time.sleep(1)
	GPIO.output(Motor2A, False)
	GPIO.output(Motor2B, False)
	

def turnLeft(speed):
	speed = checkSpeed(speed)
	print("Turning left with speed: "+str(speed))
	GPIO.output(Motor2A, GPIO.LOW)
	GPIO.output(Motor2B, GPIO.HIGH)
	goStraight(100)
	motorL.ChangeDutyCycle(speed)
	time.sleep(1)
	GPIO.output(Motor2A, False)
	GPIO.output(Motor2B, False)
	
initStart()


try:
        while True:
                if movestate==1:
                        
                        if checkdist(FrontTrig,FrontEcho)<0.6:
                                print("前方障碍......")
                                #goStraight(30)
                                #time.sleep(0.5)
                                #stop()
                                goBack(100)
                                movestate=0
                                time.sleep(1)
                                goBack(70)
                        else:
                                goStraight(100)
                                if checkdist(LeftTrig,LeftEcho)<0.3:
                                        print("zuo方障碍......")
                                        turnRight(100)
                                        goStraight(100)
                                elif checkdist(RightTrig,RightEcho)<0.3:
                                        turnLeft(100)
                                        goStraight(100)
                                else:
                                        goStraight(70)
                                
                else:
                        if checkdist(BackTrig,BackEcho)<0.6:
                                print("hou方障碍......")
                                #stop()
                                #time.sleep(2)
                                goStraight(100)
                                movestate=1
                                goStraight(70)
                        else:
                                goBack(70)
                                """
                                if checkdist(LeftTrig,LeftEcho)<0.3:
                                        turnRight(80)
                                        goStraight(80)
                                elif checkdist(RightTrig,RightEcho)<0.3:
                                        turnLeft(80)
                                        goStraight(80)
                                else:
                                        goBack(70)
                                
                            
                                """
                                
except KeyboardInterrupt:
        stop()
        GPIO.cleanup()                        



"""
try:
        while True:
                turnRight(100)
                stop()
                turnLeft(100)
             
               
except KeyboardInterrupt:
        stop()
        GPIO.cleanup()        
"""
