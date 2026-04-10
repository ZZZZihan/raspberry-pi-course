# -*- coding: utf-8 -*- 
import RPi.GPIO as GPIO
import time
import Adafruit_DHT
import tkinter as tk
sensor = Adafruit_DHT.DHT22

# sensor = sensor = Adafruit_DHT.DHT11

# A = 29
# B = 31
# C = 33
# D = 35
# E = 37   #GPIO25 为控制端
GPIO.setmode(GPIO.BOARD)
GPIO.setwarnings(False) 
GPIO.setup(29, GPIO.OUT)
GPIO.setup(31, GPIO.OUT)
GPIO.setup(33, GPIO.OUT)
GPIO.setup(35, GPIO.OUT)
GPIO.setup(37, GPIO.OUT)
pin = 4  #GPIO4,是板子的7脚
root=tk.Tk()
names=locals()
sensorcount=16
for j in range(sensorcount):
    names['tvar'+str(j)]=tk.StringVar()
    names['hvar'+str(j)]=tk.StringVar()

def select(D,C,B,A):
    GPIO.output(29,A)
    GPIO.output(31,B)
    GPIO.output(33,C)
    GPIO.output(35,D)
    time.sleep(0.5)
    return
def dht(pin):
    humidity, temperature = Adafruit_DHT.read_retry(sensor, pin,retries=2,delay_seconds=1)
    if humidity is not None and temperature is not None:
        t = round(temperature,5)
        h = round(humidity,5)
    else:
        t=0.0
        h=0.0
    return t,h

def dhtread(pin):
    temparr=[]
    humiarr=[]
    for d in range(2):
        for c in range(2):
            for b in range(2):
                for a in range(2):
                    select(d,c,b,a)
                    time.sleep(0.2)        
                    t,h=dht(pin)
                    temparr.insert(d*2**3+c*2**2+b*2+a,t)
                    humiarr.insert(d*2**3+c*2**2+b*2+a,h)
    return temparr,humiarr

def disp():
    root.title("机房环境多参数测量系统")
    root.geometry('1024x768')
    tk.Label(root,text=' 机房环境多参数测量系统',font = 'Helvetica -30 bold',fg = 'red').place(x=300,y=10,anchor='nw')#将模块的左上方固定在坐标（10，100）上
    
    for i in range(sensorcount):
        names['lb'+str(i)]=tk.Label(root,text="温度"+str(i)+":",font = 'Helvetica -20 bold').place(x=100,y=60+i*30,anchor='nw')
        names['lb'+str(i)]=tk.Label(root,textvariable=names.get('tvar'+str(i)),font = 'Helvetica -20 bold').place(x=200,y=60+i*30,anchor='nw')
        names['lb'+str(i)]=tk.Label(root,text="湿度"+str(i)+":",font = 'Helvetica -20 bold').place(x=300,y=60+i*30,anchor='nw')
        names['lb'+str(i)]=tk.Label(root,textvariable=names.get('hvar'+str(i)),font = 'Helvetica -20 bold').place(x=400,y=60+i*30,anchor='nw')


def getdata():
    tempa,humia=dhtread(pin)
    
    for k in range(sensorcount):
        names.get('tvar'+str(k)).set(tempa[k])
        names.get('hvar'+str(k)).set(humia[k])
    root.after(10000,getdata)
    
disp()

getdata()
root.mainloop()
