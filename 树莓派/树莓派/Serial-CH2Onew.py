# -*- coding: utf-8 -*
import serial
import time
ser0 = serial.Serial('/dev/serial0', 9600)
if ser0.isOpen == False:
    ser0.open()                # 打开串口
#ser.write(b"Raspberry pi is ready")
def ch2o(ser):
        n=0
        r_data=ser.read()
        print("r_data=",r_data)
        time.sleep(0.3)
        data_left=ser.inWaiting()               # 获得缓冲区字符
        print("data_left=",data_left)
        r_data+=ser.read(data_left)
        if 9 != len(r_data):
            print("error length:%d" %len(r_data))
            n=0
            
        else:
            n=(((r_data[4])*256+(r_data[5]))*1.23)/1000.0

        return n    
try:
    while True:
            n=ch2o(ser0)
            
            print(round(n,6))
            time.sleep(5)
            ser0.flushInput() 
except KeyboardInterrupt:
    ser.close()
