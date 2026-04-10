import RPi.GPIO as GPIO
import time
import signal
import atexit
 
atexit.register(GPIO.cleanup)  
 
servopindz = 4
servopinyc= 5
servopinzc = 23
servopinsc = 26
GPIO.setmode(GPIO.BCM)
GPIO.setup(servopindz, GPIO.OUT, initial=False)
GPIO.setup(servopinyc, GPIO.OUT, initial=False)
GPIO.setup(servopinzc, GPIO.OUT, initial=False)
GPIO.setup(servopinsc, GPIO.OUT, initial=False)

pdz = GPIO.PWM(servopindz,50) #50HZ
pdz.start(0)
pyc = GPIO.PWM(servopinyc,50) #50HZ
pyc.start(0)
pzc = GPIO.PWM(servopinzc,50) #50HZ
pzc.start(0)
psc= GPIO.PWM(servopinsc,50) #50HZ
psc.start(0)
time.sleep(2)


""" 
p.ChangeDutyCycle(0)                  #归零信号
time.sleep(0.2)
p.ChangeDutyCycle(12.10) #设置转动角度
time.sleep(0.02)                      #等该20ms周期结束
p.ChangeDutyCycle(0)                  #归零信号
time.sleep(0.2)
""" 
while(True):
  for i in range(0,181,30):
    pdz.ChangeDutyCycle(2.5 + 10 * i / 180) #设置转动角度
    pyc.ChangeDutyCycle(2.5 + 10 * i / 180) #设置转动角度
    pzc.ChangeDutyCycle(2.5 + 10 * i / 180) #设置转动角度
    psc.ChangeDutyCycle(12.5 - 10 * i / 180) #设置转动角度
    time.sleep(0.02)                      #等该20ms周期结束
    print("Ni")
    pdz.ChangeDutyCycle(0)                  #归零信号
    pyc.ChangeDutyCycle(0)                  #归零信号
    pzc.ChangeDutyCycle(0)                  #归零信号
    psc.ChangeDutyCycle(0)                  #归零信号
    time.sleep(0.2)
  for i in range(181,0,-30):
    pdz.ChangeDutyCycle(2.5 + 10 * i / 180) #设置转动角度
    pyc.ChangeDutyCycle(2.5 + 10 * i / 180) #设置转动角度
    pzc.ChangeDutyCycle(2.5 + 10 * i / 180) #设置转动角度
    psc.ChangeDutyCycle(12.5 - 10 * i / 180) #设置转动角度
    time.sleep(0.02)
    print("Zheng")
    pdz.ChangeDutyCycle(0)                  #归零信号
    pyc.ChangeDutyCycle(0)                  #归零信号
    pzc.ChangeDutyCycle(0)                  #归零信号
    psc.ChangeDutyCycle(0)                  #归零信号
    time.sleep(0.2)

GPIO.cleanup()
