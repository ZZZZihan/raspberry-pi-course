# -*- coding: utf-8 -*
import serial
import time
ser = serial.Serial('/dev/serial0', 9600)
if ser.isOpen == False:
    ser.open()                # 打开串口
#ser.write(b"Raspberry pi is ready")
try:
    while True:
        r_data=ser.read()
        time.sleep(0.3)
        data_left=ser.inWaiting()               # 获得缓冲区字符
        r_data+=ser.read(data_left)
        if 9 != len(r_data):
            print("error length:%d" %len(r_data))
            continue
        else:
            n=0
            n=((r_data[4])*256+(r_data[5]))*1.23
            print(n/1000.0)
except KeyboardInterrupt:
    ser.close()
