# 第三章 数模转换板（D/A）实验

> 所属部分：第三部分 人工智能开发系统编程


## 数模转换板（D/A介绍）

单片机是一个典型的数字系统，数字系统只能呢个对输入的数字信号进行处理，其输出信号也是数字的。但工业或者生活中的很多量都是模拟量，这些模拟量可以通过传感器变成与之对应的电压、电流等模拟量。为了实现数字系统对这些电模拟量的测量，运算和控制，就需要一个模拟量和数字量之间的相互转化的过程。

D/A是数字量到模拟量的转换，依靠的是数模转换器(Digital to Analog
Converter)，简称DAC。A/D是模拟量到数字量的转换，依靠的是模数转换器(Analog
to Digital
Converter)，简称ADC。它们的道理是完全一样的，只是转换方向不同，因此我们讲解过程主要以A/D为例来讲解。 \
什么是模拟量？就是指变量在一定范围内连续变化的量，总之，任何两个数字之间都有无限个中间值，所以称之为连续变化的量，也就是模拟量。ADC就是起到把连续的信号用离散的数字表达出来的作用，因此数模转换器只能完成定量的测量，不能完成定性的测量。

## 2.水位传感器

<img src="../../media/image230.jpeg"
style="width:2.53342in;height:0.96438in" alt="IMG_20180508_170347" />

图 3.2-1水位传感器

介绍：水位传感器示通过具有一系列的暴露的平行导线迹测量其水滴、水量大小从而判断水位，完成水量到模拟信号的转换，输出的模拟值可以直接被程序中函数所应用。达到水位报警的功效。

实验步骤：

①如图3.2-2所示，用S01专用线将PCF8951电路板和人工智能开发系统S01接口连在一起，再讲水位传感器接在PCF8951上的GND接口。连接方法如图3.2-2所示。

<img src="../../media/image231.jpeg"
style="width:3.01944in;height:1.68194in" alt="IMG_20180514_161912" /><img src="../../media/image232.jpeg"
style="width:1.77431in;height:2.36667in" alt="IMG_20180514_162130" /><img src="../../media/image233.jpeg"
style="width:2.79861in;height:1.49583in" alt="IMG_20180514_162237" />

图 3.2-2水位传感器连接电路

②执行“S1-pcf8591（水位）模拟量.py”文件。

③向两倍中注入适量的水，将水位传感器垂直放置，水位刚好可以达到传感器中部，显示此时测得的电压。

“S1-pcf8591（水位）模拟量.py”文件代码：

\# -\*- coding: utf-8 -\*-

\#py文件为utf-8格式，否则无法写入中文注释。

\#import RPi.GPIO as GPIO

import time

import smbus \# 导入smbus模块。

bus = smbus.SMBus(1)
\#在人工智能开发系统中，I2C设备位于I2C-1，所以此处的编号为1

addr = 0x48

A0=0x40

A1=0x41

A2=0x42

A3=0x43

while True:

\#用来读取数据，第一参数用来读的基地址，第二个参数用来读取数据

data3=bus.read_byte_data(addr,A0)

\#读取的数字与实际输出进行换算

depth=(data3/139.0)\*4.0

\#打印测量结果

print("ch0-水深深度: %0.2f cm " %depth)

\#每隔一秒检测一次

time.sleep(1)

说明：1.水深传感器检测到的数据被写进A0中。通过调用smbus模块中的read_byte_data函数将芯片中的数据读取出来。2.while
true用法是可以使循环一直进行，当用户按下Ctrl+C时停止。

测试结果：

<img src="../../media/image234.jpeg"
style="width:2.04306in;height:2.47708in" alt="IMG_20180508_171137" />

图 3.2-3水位传感器实验结果

## 3.土壤湿度传感器

这里用到这两种土壤湿度传感器：

<img src="../../media/image235.jpeg"
style="width:2.50625in;height:1.99167in" alt="IMG_20180508_170452" />

<img src="../../media/image236.jpeg"
style="width:2.82153in;height:1.22917in" alt="IMG_20180508_170442" />

图 3.3-1土壤湿度传感器1

图 3.3-2土壤湿度传感器2

介绍：它利用电磁脉冲原理、根据电磁波在介质中传播频率来测量土壤的表观[介电常数](https://baike.baidu.com/item/%E4%BB%8B%E7%94%B5%E5%B8%B8%E6%95%B0/1017137)(ε)，从而得到土壤容积含水量(θv)。

实验步骤：

①用S01专用线将PCF591电路板和人工智能开发系统S01接口连在一起，再讲土壤湿度传感器接在PCF8591上的GND接口。如图3.3-3所示连接好电路。模块中蓝色的电位器是用于土壤湿度的阈值调节。顺时针调节，控制的湿度会越大，逆时针越小。

<img src="../../media/image237.jpeg"
style="width:1.99167in;height:2.27014in" alt="IMG_20180516_092819" />

图 3.3-3土壤湿度传感器连接电路

②分别执行“S1-pcf8591（土壤湿度1）模拟量.py”
、“S1-pcf8591（土壤湿度2）模拟量.py”文件。

③将传感器插入湿润的土壤中，即可读取数据。

代码：

\# -\*- coding: utf-8 -\*-

\#import RPi.GPIO as GPIO

import time

import smbus

bus = smbus.SMBus(1)

addr = 0x48

A0=0x40

A1=0x41

A2=0x42

A3=0x43

while True:

data1=bus.read_byte_data(addr,A1) \#用来读取数据

humidity1=(data1/255.0)\*100.0 \#换算

print("ch1-土壤湿度1: %0.2f " %humidity1) \#0.2f表示取小数点后两位

time.sleep(1)

data2=bus.read_byte_data(addr,A2)

humidity2=(data2/255.0)\*100.0

print("ch2-土壤湿度2: %0.2f " %humidity2)

time.sleep(1)

说明：这里的代码与第一个实验大同小异，读取的数据不一样还有换算公式不一样之外，其他的没什么不同。

<img src="../../media/image238.jpeg"
style="width:2.17847in;height:3.01181in" alt="IMG_20180508_171734" />测试结果：

<img src="../../media/image239.jpeg"
style="width:2.02917in;height:3.01111in" alt="IMG_20180508_171840" />

图 3.3-4土壤湿度传感器1 图 3.3-5土壤湿度传感器2

## 4.光照强度传感器

<img src="../../media/image240.jpeg"
style="width:2.38056in;height:1.32153in" />

图 3.4-1光照强度传感器

介绍：光照度变送器采用对弱光也有较高灵敏度的硅兰光伏探测器作为传感器。可以对光照强度进行定量分析。

实验过程：

①用S01专用线将PCF8591电路板和人工智能开发系统S01接口连在一起，再讲光照强度传感器接在PCF8591上的GND接口。如图3.4-2所示。

<img src="../../media/image241.jpeg"
style="width:2in;height:1.69792in" />

图 3.4-2光照强度传感器连接电路

②执行“S1-光照强度GY-30.py”文件。

③分别在光照条件好的地方和比较昏暗的地方测试，比较结果的差距。

“S1-光照强度GY-30.py”文件代码：

\# -\*- coding: utf-8 -\*-

\#import RPi.GPIO as GPIO

import time

import smbus

bus = smbus.SMBus(1)

addr = 0x48

A0=0x40

A1=0x41

A2=0x42

A3=0x43

while True:

\#bus.write_byte(addr,A1)

data=bus.read_byte_data(addr,A0)

\#data = bus.read_i2c_block_data(addr,0x91)

depth=(data/650)\*4

print("depth: %0.2f cm " %depth)

time.sleep(1)

实验结果：

<img src="../../media/image242.jpeg"
style="width:2.27778in;height:1.92778in" alt="IMG_20180508_172851" />

图 3.4-3光照强度传感器实验结果

