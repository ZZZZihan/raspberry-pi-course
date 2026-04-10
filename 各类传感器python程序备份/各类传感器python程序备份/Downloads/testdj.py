#!/usr/bin/python
#coding: utf8
import RPi.GPIO as GPIO
import time
GPIO.setmode(GPIO.BCM)
GPIO.setwarnings(False)
Motor1A = 26
Motor1B = 12
Motor1E = 20 	#使能通道A



#print("Setting up GPIO pins")
GPIO.setup(Motor1A, GPIO.OUT)
GPIO.setup(Motor1B, GPIO.OUT)
GPIO.setup(Motor1E, GPIO.OUT)

#第3号针，GPIO2
GPIO.setup(2,GPIO.OUT,initial=GPIO.LOW)
#第5号针，GPIO3
GPIO.setup(3,GPIO.IN)

#print("Warming up engines")

motorR = GPIO.PWM(Motor1E,100)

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


def checkSpeed(speed):
	print("速度检测")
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
	motorR.ChangeDutyCycle(0)
	time.sleep(3)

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
	GPIO.output(Motor1A, GPIO.HIGH)
	GPIO.output(Motor1B, GPIO.LOW)
	motorR.ChangeDutyCycle(80)

def turnLeft(speed):
	speed = checkSpeed(speed)
	print("Turning left with speed: "+str(speed))
	GPIO.output(Motor1A, False)
	GPIO.output(Motor1B, False)
	motorR.ChangeDutyCycle(80)
initStart()
try:
        while True:
                if checkdist()<0.5
                        goStraight(30)
                else:
                        goStraight(60)
except KeyboardInterrupt:
        stop()
        GPIO.cleanup()                        


