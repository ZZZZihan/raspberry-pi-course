# 第八章．GPIO

> 所属部分：第二部分 Python教程


再下面第三部分我们将在人工智能开发系统中使用GPIO进行对一些硬件传感器的编程。

## 安装

**安装pip：**

下载文件 wget https://bootstrap.pypa.io/get-pip.py
--no-check-certificate 执行安装 python get-pip.py

这样就安装好了pip，Python中所用的各种库都可以通过pip下载。

**安装GPIO：**

pip install RPi.GPIO

**配置环境：**

> sudo apt-get install python-dev \
> sudo apt-get install python-rpi.gpio \
> sudo apt-get install python-serial

## 人工智能开发系统编号方式

在人工智能开发系统上，GPIO接口由40个针脚（PIN）组成。每个针脚都可以用导线和外部设备相连。你可以通过焊接的方式来把导线固定在PIN上，也可以用母型的跳线套接在PIN上。

人工智能开发系统的40个PIN中，有固定输出的5V（2、4号PIN）、3.3V（1、17号PIN）和地线（Ground，6、9、14、20、25、30、34、39）。如果一个电路两端接在，5V和地线之间，该电路就会获得5V的电压输入。27和28号PIN标着ID_SD和ID_SC。它们是两个特殊的PIN。它们属于ID
EEPROM (Electrically Erasable Programmable Read-Only
Memory) 接口，用于和拓展人工智能开发系统功能的附加电路板通信。其他的PIN大多编程GPIOX的编号，如GPIO14。人工智能开发系统的操作系统中，会用GPIO的编号14来指代这个PIN，而不是位置编号的8。有一些PIN除了GPIO功能外，还提供了高级端口功能。比如说，GPIO14和GPIO15就同时可以充当UART端口。此外，GPIO上还能找到I2C和SPI端口。如图8.2所示。

<img src="../../media/image197.jpeg"
style="width:1.96736in;height:2.92639in" />

图 8.2-1 人工智能开发系统编号方式

<img src="../../media/image198.png"
style="width:3.25556in;height:3.14097in" />

图 8.2-2 人工智能开发系统编号方式

在计算机中，通常用高、低两个电压来表示二进制的1和0。人工智能开发系统也是如此。GPIO用相同的方式来表示数据。每个GPIO的PIN都能处于输入或输出状态。当处于输出状态时，系统可以把1或0传给该PIN。如果是1，那么对应的物理PIN向外输出3.3V的高电压，否则输出0V的低电压。相应的，处于输入状态的PIN可以探测物理PIN上的电压。如果是高电压，那么该PIN将向系统返回1，否则返回0。就是利用上述简单机制，GPIO实现了和物理电路的互动。

## 3.使用PythonGPIO库

**导入模块**

RPi.GPIO包允许我们用类的方式控制GPIO引脚，我们以导入模块作为开始：

import RPi.GPIO as GPIO

这可以让我们通过简单地使用GPIO来代替它的全名RPi.GPIO。

**指定操作模式**

下一步是指定我们使用模块的模式。还记得我们提过的人工智能开发系统和那个CPU引脚数量不同吗？这是关键之处。你需要在这两个系统之间选择：

GPIO.setmode(GPIO.BOARD) \# 人工智能开发系统

\# 或

GPIO.setmode(GPIO.BCM) \# CPU

**建立通道**

下一步我们需要建立想要的通道作为输入或输出，我们可以这样做：

GPIO.setmode(channel, GPIO.IN) \# 输入通道

\# 或

GPIO.setmode(channel, GPIO.OUT) \# 输出通道

例如，对于LED闪烁，我们将线路板上的7号引脚连接到LED。这意味着我们必须把那个引脚配置为输出通道。同样，重述一遍，线路板的7号引脚是映射到CPu的GPIO
4引脚上，所以你要做：

GPIO.setup(7, GPIO.OUT) \# 如果使用BOARD编号系统

\# 或

GPIO.setup(4, GPIO.OUT) \# 如果使用BCM编号系统

建议使用BOARD编号系统，因为它用起来更简单。其实你用那一个无关紧要，只要你选择好一个，用它就好。

**驱动通道**（原文：Drive a channel）

下一步是驱动通道为高或低（原文是：Next step is to drive the channel high
or low.），可以这样写：

GPIO.output(channel, state)

例如：要驱动第7引脚为高（原文是：to drive pin 7 high）：

GPIO.output(7, True)

\# 或

GPIO.output(7, GPIO.HIGH)

\# 或

GPIO.output(7, 1)

同样，驱动7号引脚为低（原文：to drive the same 7 low）：

GPIO.output(7, False)

\# 或

GPIO.output(7, GPIO.LOW)

\# 或

GPIO.output(7, 0)

**读通道**（原文：Read channel）

为了读取任何一个GPIO引脚的值，简单地写：

GPIO.input(channel)

input()方法可以读取目前通道的输出

我们将在这次教程的后面学到如何使用它。因为我们所有的引脚都是输出引脚，所以我们在LED闪烁中不需要。

**清除**（原文：clearup）

一旦我们完成GPIO的操作，我们需要清除并释放掉任何我们已经使用过的资源。这个不是必须要求，但是它是一个良好的编程习惯，你要做的就是：

GPIO.clearnup()

**考虑计时**

你需要知道的另一件事是延时的概念，它指的是当LED闪烁的时候，你确实是想看到它闪烁，而不应该是它闪烁得太快，以至于你看到它一直是亮的，或者是它闪烁得太慢，以至于你看到它的状态一直是亮的或暗的。同样，你也需要控制LED闪烁速度（比方说你想要LED没1/4秒闪烁一次）。所以我们要做：

打开LED

等待一会儿

关闭LED

等待一会儿

重复1-4步

为了实现上面提到的步骤2和步骤4，Python有一个可以调用做同样的事的sleep()函数的time库（原文是：Python
has a time library which has a function called sleep() which does
exactly the same thing!）。下面是我们使用的方法：

import time \# 导入'time'库

time.sleep(n) \# 睡眠n秒

我觉得我们要开始编程了。我假定你已经熟悉了一些基本的Python程序，如果你不熟悉Python，你可以先学一下，然后回来！

## 4.一起编码吧

介绍的已经差不多了，是时候同学自己开始编程了！我们将用Python
2.7.3写代码，为了可以写代码，打开你最喜欢的文本编辑器（如gedit,
Geany等）。通常对于Python来说，我们更喜欢用IDLE，所以我们去命令行，输入：

sudo idle

我们需要用超级用户（管理员）权限运行IDLE，因为RPi.GPIO库需要控制硬件引脚的权限。不要打开IDLE
3，我们不用Python 3。

接下来，敲写如下代码：

import RPi.GPIO as GPIO \## 导入GPIO库

import time \## 导入time库

pin = 7 \## 使用7号引脚

GPIO.setmode(GPIO.BOARD) \## 使用BOARD引脚编号

GPIO.setup(pin, GPIO.OUT) \## 设置7号引脚为输出通道

for i in range(0,20): \## 重复20次

GPIO.output(pin, GPIO.HIGH) \## 打开GPIO引脚（HIGH）

time.sleep(1) \## 等待1秒钟

GPIO.output(pin, PGIO.LOW) \## 关闭GPIO引脚（LOW）

time.sleep(1) \## 等待1秒钟

GPIO.cleanup() \## 清除，释放资源

完成后，保存文件并以你希望的名字命名（像：blinky.py）。然后，点击F5运行它，如果你敲错了代码，你会看到错误框弹出。如果它说某种语法错误，请检查确保你正在运行IDLE而不是IDLE3。如果它提示权限不足，确保你用过超级用户（管理员）身份运行IDLE（通过使用sudo）。

你也可以通过通过命令行在工作目录敲如下代码来运行这个Python文件：

sudo python blinky.py

你看到了什么？你的LED闪烁了吗？如果一切进展顺利，你的LED就会闪烁，但是只有一次。那是因为我们还没有实现循环！让我们修改代码：

import RPi.GPIO as GPIO \## 导入GPIO库

import time \## 导入time库

pin = 7 \## 使用7号引脚

GPIO.setmode(GPIO.BOARD) \## 使用BOARD引脚编号

GPIO.setup(pin, GPIO.OUT) \## 设置7号引脚输出

for i in range(0, 20): \## 重复20次

GPIO.output(pin, GPIO.HIGH) \## 打开GPIO引脚（HIGH）

time.sleep(1) \## 等1秒

GPIO.output(pin, GPIO.LOW) \## 关闭GPIO引脚（LOW）

time.sleep(1) \## 等1秒

PIO.cleanup() \## 清除

确保你正确使用制表符缩进代码而不是空格。

Python严格依赖合适的代码缩进，保存并运行它。你看到了什么？LED闪烁了20次了吗？哇哦？！好棒！干得漂亮！:)

现在试着玩玩！改变循环重复的次数，改变延迟的时间等。

但是为什么只闪烁20次呢？如果你想永远闪烁怎么办呢？！为了实现这个效果，你需要用下面的代码替换for循环：

while True:

\# 循环代码从这里开始

\# 这个循环无限制地迭代下去

\# 因为循环的条件永远是True

## 5.扩展阅读

**轮询检测/中断和边沿检测**

1.轮询（polling）检测：\
if GPIO.input(pin):\
    print 'Input is High'\
else:\
    print 'Input is Low'\
**中断和边沿检测：\**
wait_for_edge()函数

add_event_detect() 函数 
--该函数对一个引脚进行监听，一旦引脚输入状态发生了改变，调用event_detected()函数会返回true\
event_detected()函数   -----在检测到边缘时执行线程回调函数\
1.wait_for_edge函数：函数被设计用于在检测到边沿之前阻止程序的运行：\
wait_for_edge()函数被设计用于在检测到边沿之前阻止程序的运行。实例：

GPIO.wait_for_edge(pin,GPIO.RISING)--可以使用

GPIO.RISING,GPIO.FALLING,GPIO.BOTH对边沿进行检测。这种方式占用的CPU资源少。

实例：

\# wait for up to 5 seconds for a rising edge (timeout is in
milliseconds)

channel = GPIO.wait_for_edge(channel, GPIO_RISING, timeout=5000)\
if channel is None:\
    print('Timeout occurred')\
else:\
    print('Edge detected on channel', channel)\
\#设置一个超时参数，如果超时，程序将继续运行。如果没有超时参数，程序将一直等待边沿。\
\
2.add_event_detect() 函数  --该函数对一个引脚进行监听，\
一旦引脚输入状态发生了改变，调用event_detected()函数会返回True\
实例：\
GPIO.add_event_detect(channel, GPIO.RISING)  \# add rising edge
detection on a channel\
do_something()\
// 下面的代码放在一个线程循环执行。\
if GPIO.event_detected(channel):\
  print('Button pressed')\
注：event_detected()/\*\*\*多用于循环\*\*\*\*/

event_detected()函数被用于循环中有其他东西时使用，不同于轮询的是，他不会错过当cpu忙于其他事物时的输入状态的\
改变。这在类似使用Pygame或PyQt时主循环实时监听和响应GUI的时间是很有用的。\
线程回调：\
RPi.GPIO为回调函数另外开启一个线程。这意味这回调函数可以和你的主程序同时运行，及时的对边沿做出响应。\
实例：\
def my_callback(pin):\
    print '这是一个边沿事件的回调函数'\
    print '在%d通道上进行的边沿检测'%pin\
    print '该程序与我的主程序在不同的进程中'\
GPIO.add_event_detect(pin,GPIO.RISING,callback=my_callback)\
pass#其他代码\
event_detected()的值，还算是比较麻烦的。\
不过可采用另一种办法轻松检测状态，这种方式是直接传入一个**回调函数：\**
def my_callback(channel):\
    print('This is a edge event callback function!')\
    print('Edge detected on channel %s'%channel)\
    print('This is run in a different thread to your main program')\
GPIO.add_event_detect(channel, GPIO.RISING, callback=my_callback)\
如果你想设置多个回调函数，可以这样：\
def my_callback_one(channel):\
    print('Callback one')\
\
def my_callback_two(channel):\
    print('Callback two')\
\
GPIO.add_event_detect(channel, GPIO.RISING)\
GPIO.add_event_callback(channel, my_callback_one)\
GPIO.add_event_callback(channel, my_callback_two)\
注意：回调触发时，并不会同时执行回调函数，而是根据设置的顺序调用它们。

**实例应用**：点亮led灯\
import RPi.GPIO as GPIO  //引入函数库\
import time\
\
RPi.GPIO.setmode(GPIO.BOARD)  //设置引脚编号规则\
RPi.GPIO.setup(11, RPi.GPIO.OUT)    //将11号引脚设置成输出模式\
\
while True\
    GPIO.output(channel, 1)   //将引脚的状态设置为高电平，此时LED亮了\
    time.sleep(1)   //程序休眠1秒钟，让LED亮1秒\
    GPIO.output(channel, 0)   //将引脚状态设置为低电平，此时LED灭了\
    time.sleep(1)   //程序休眠1秒钟，让LED灭1秒\
\
GPIO.cleanup()    //程序的最后别忘记清除所有资源

保存，并退出文件。执行python3
main.py，即可观看效果。Ctrl+C可以关闭程序。

此外，不妨也试试其它的函数吧，增强印象。

**使用PWM**

这个python函数库还支持PWM模式的输出，我们可以利用PWM来制作呼吸灯效果。详情看代码：

import time

import RPi.GPIO as GPIO //引入库

GPIO.setmode(GPIO.BOARD) //设置编号方式

GPIO.setup(12, GPIO.OUT) //设置12号引脚为输出模式

p = GPIO.PWM(12, 50) //将12号引脚初始化为PWM实例 ，频率为50Hz

p.start(0) //开始脉宽调制，参数范围为： (0.0 \<= dc \<= 100.0)try:

while 1:

for dc in range(0, 101, 5):

p.ChangeDutyCycle(dc)

//修改占空比 参数范围为：(0.0 \<= dc \<= 100.0)

time.sleep(0.1)

for dc in range(100, -1, -5):

p.ChangeDutyCycle(dc)

time.sleep(0.1)

except KeyboardInterrupt:

pass

p.stop() //停止输出PWM波

GPIO.cleanup() //清除

