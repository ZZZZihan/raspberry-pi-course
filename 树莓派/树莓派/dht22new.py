#引入Adafruit_DHT
import Adafruit_DHT
#定义sensor型号为DHT22
sensor = Adafruit_DHT.DHT22
#定义引脚为27（BOARD编码为13）
pin = 24
#循环
def dht(pin):
    humidity, temperature = Adafruit_DHT.read_retry(sensor, pin,retries=2,delay_seconds=1)
    if humidity is not None and temperature is not None:
        t = round(temperature,5)
        h = round(humidity,5)
    else:
        dht(pin)
    return t,h
def getdata():
    temp,humi=dht(pin)
    return temp,humi

while True:
	try:
		#读取温湿度数据到temp和hu两个变量中
		hu, temp =getdata()
		#打印出结果
		print(hu)
		print(temp)
		#print('temp:{0:0.1f} hu:{1}'.format(temp,hu))
		#循环延迟设为3秒
		#time.sleep(5)
	except RuntimeError as e:
		print("error\n{0}".format(e))
	except:
		print("error\nFailed to read sensor data!")
