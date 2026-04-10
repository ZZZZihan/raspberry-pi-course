# -*- coding: utf-8 -*- 
import RPi.GPIO as GPIO
import time
import Adafruit_DHT
import tkinter as tk
import serial
import adcnew
import math

'''ADC在树莓派上的I2C地址'''
address = 0x48
i2cdev = adcnew.Pcf8591(address)

sensor = Adafruit_DHT.DHT22
pin = 24

GPIO.setmode(GPIO.BCM)
GPIO.setwarnings(False) 

# B-GPIO口
pina = 21

# A-GPIO口
pinb= 20

GPIO.setup(pina, GPIO.IN, pull_up_down=GPIO.PUD_DOWN)
GPIO.setup(pinb, GPIO.IN, pull_up_down=GPIO.PUD_DOWN)
ser0 = serial.Serial('/dev/serial0', 9600)




root=tk.Tk()
names=locals()
names['tvar']=tk.StringVar()
names['hvar']=tk.StringVar()
names['dvar']=tk.StringVar()
names['cvar']=tk.StringVar()
names['fvar']=tk.StringVar()
names['bvar']=tk.StringVar()
names['fvar1']=tk.StringVar()
names['bvar1']=tk.StringVar()

names['sfvar']=tk.StringVar()
names['sbvar']=tk.StringVar()
names['sfvar1']=tk.StringVar()
names['sbvar1']=tk.StringVar()

def dht(pin):
    humidity, temperature = Adafruit_DHT.read_retry(sensor, pin,retries=2,delay_seconds=1)
    if humidity is not None and temperature is not None:
        t = round(temperature,5)
        h = round(humidity,5)
    else:
        t=0
        h=0
    return t,h

def ch2o(ser):
        if ser.isOpen == False:
            ser.open()                # 打开串口
        n=0
        r_data=ser.read()
        time.sleep(0.3)
        data_left=ser.inWaiting()               # 获得缓冲区字符
        r_data+=ser.read(data_left)
        #ser.close()
        if 9 != len(r_data):
            print("error length:%d" %len(r_data))
            n=0
        else:
            n=(((r_data[4])*256+(r_data[5]))*1.23)/1000.0
        return round(n,6)
    
def airdegree(PINA,PINB):
        degree=""
        if ((GPIO.input(PINA) == 0) and (GPIO.input(PINB) == 0 )):
            degree="优"
            time.sleep(3)            
        elif ((GPIO.input(PINA) == 0) and (GPIO.input(PINB) == 1 )):
            degree="良"
            time.sleep(3)
        elif ((GPIO.input(PINA) == 1) and (GPIO.input(PINB) == 0 )):
            degree="中"
            time.sleep(3)
        elif ((GPIO.input(PINA) == 1) and (GPIO.input(PINB) == 1 )):
            degree="差"
            time.sleep(3)
        else:
            degree="检测中"
            time.sleep(3)
        return degree
def msp1100(channel):
    '''返回MS1100的所有测量结果'''
    vout = i2cdev.Read(channel)
    #print("channel--"+str(channel)+"---Vout:"+str(vout))
    logFormaldehyde = (-2.631) + 1.528 * (vout) + (- 0.125) * vout * vout
    logFormaldehyde1 = (-1.095) + 0.627* (vout) 
    logToluene = (-7.071) + 2.852 * vout + (-0.210) * vout * vout
    logToluene1 = (-3.478) + 1.104* vout
    return [1.23*math.pow(10, logFormaldehyde), 1.23*math.pow(10, logToluene),1.23*math.pow(10, logFormaldehyde1), 1.23*math.pow(10, logToluene1)]

'''返回甲醛浓度'''
def formaldehyde(channel = 1):
    '''channel 为Aout接在ADC上的通道'''
    return round((msp1100(channel)[0]),5)

'''返回苯浓度'''
def toluene(channel = 1):
    '''channel 为Aout接在ADC上的通道'''
    return round((msp1100(channel)[3]),5)

def disp():
    root.title("环境多参数检测系统")
    root.geometry('800x500')
    tk.Label(root,text=' 环境检测系统',font = 'Helvetica -70 bold',fg = 'red').place(x=100,y=10,anchor='nw')#将模块的左上方固定在坐标（10，100）上
    names['lb1']=tk.Label(root,text="温度"+":",font = 'Helvetica -40 bold').place(x=50,y=100,anchor='nw')
    names['lb1']=tk.Label(root,textvariable=names.get('tvar'),font = 'Helvetica -40 bold').place(x=200,y=100,anchor='nw')
    names['lb1']=tk.Label(root,text="湿度"+":",font = 'Helvetica -40 bold').place(x=400,y=100,anchor='nw')
    names['lb1']=tk.Label(root,textvariable=names.get('hvar'),font = 'Helvetica -40 bold').place(x=600,y=100,anchor='nw')
    names['lb1']=tk.Label(root,text="甲醛含量（mg/m3）"+":",font = 'Helvetica -40 bold').place(x=100,y=150,anchor='nw')
    names['lb1']=tk.Label(root,textvariable=names.get('cvar'),font = 'Helvetica -40 bold').place(x=600,y=150,anchor='nw')
    names['lb1']=tk.Label(root,text="空气质量等级"+":",font = 'Helvetica -40 bold').place(x=100,y=200,anchor='nw')
    names['lb1']=tk.Label(root,textvariable=names.get('dvar'),font = 'Helvetica -40 bold').place(x=600,y=200,anchor='nw')

    names['lb1']=tk.Label(root,text="S1甲醛"+":",font = 'Helvetica -40 bold').place(x=50,y=300,anchor='nw')
    names['lb1']=tk.Label(root,textvariable=names.get('fvar'),font = 'Helvetica -40 bold').place(x=200,y=300,anchor='nw')
    names['lb1']=tk.Label(root,text="S1甲苯"+":",font = 'Helvetica -40 bold').place(x=400,y=300,anchor='nw')
    names['lb1']=tk.Label(root,textvariable=names.get('bvar'),font = 'Helvetica -40 bold').place(x=600,y=300,anchor='nw')

    names['lb1']=tk.Label(root,text="S1甲醛1"+":",font = 'Helvetica -40 bold').place(x=30,y=350,anchor='nw')
    names['lb1']=tk.Label(root,textvariable=names.get('fvar1'),font = 'Helvetica -40 bold').place(x=200,y=350,anchor='nw')
    names['lb1']=tk.Label(root,text="S1甲苯1"+":",font = 'Helvetica -40 bold').place(x=400,y=350,anchor='nw')
    names['lb1']=tk.Label(root,textvariable=names.get('bvar1'),font = 'Helvetica -40 bold').place(x=600,y=350,anchor='nw')



    names['lb1']=tk.Label(root,text="S2甲醛"+":",font = 'Helvetica -40 bold').place(x=50,y=400,anchor='nw')
    names['lb1']=tk.Label(root,textvariable=names.get('sfvar'),font = 'Helvetica -40 bold').place(x=200,y=400,anchor='nw')
    names['lb1']=tk.Label(root,text="S2甲苯"+":",font = 'Helvetica -40 bold').place(x=400,y=400,anchor='nw')
    names['lb1']=tk.Label(root,textvariable=names.get('sbvar'),font = 'Helvetica -40 bold').place(x=600,y=400,anchor='nw')

    names['lb1']=tk.Label(root,text="S2甲醛1"+":",font = 'Helvetica -40 bold').place(x=30,y=450,anchor='nw')
    names['lb1']=tk.Label(root,textvariable=names.get('sfvar1'),font = 'Helvetica -40 bold').place(x=200,y=450,anchor='nw')
    names['lb1']=tk.Label(root,text="S2甲苯1"+":",font = 'Helvetica -40 bold').place(x=400,y=450,anchor='nw')
    names['lb1']=tk.Label(root,textvariable=names.get('sbvar1'),font = 'Helvetica -40 bold').place(x=600,y=450,anchor='nw')



def getdata():
    ser0.flushInput() 
    ch2oa=ch2o(ser0)
    tempa,humia=dht(pin)
    degreea=airdegree(pina,pinb)
    #formaldehydea=formaldehyde()
    #toluenea=toluene()
    if(tempa!=0 or humia!=0):
        names.get('tvar').set(tempa)
        names.get('hvar').set(humia)
    names.get('dvar').set(degreea)
    names.get('cvar').set(ch2oa)
    names.get('fvar').set(round((msp1100(1)[0]),5))
    names.get('bvar').set(round((msp1100(1)[1]),5))
    names.get('fvar1').set(round((msp1100(1)[2]),5))
    names.get('bvar1').set(round((msp1100(1)[3]),5))
    #time.sleep(1)  
    names.get('sfvar').set(round((msp1100(3)[0]),5))
    names.get('sbvar').set(round((msp1100(3)[1]),5))
    names.get('sfvar1').set(round((msp1100(3)[2]),5))
    names.get('sbvar1').set(round((msp1100(3)[3]),5))    
    
    root.after(1000,getdata)
disp()

getdata()
root.mainloop()
