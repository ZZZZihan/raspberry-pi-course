# 第七章．Python 面向对象

> 所属部分：第二部分 Python教程


Python从设计之初就已经是一门面向对象的语言，正因为如此，在Python中创建一个类和对象是很容易的。本章节我们将详细介绍Python的面向对象编程。

如果你以前没有接触过面向对象的编程语言，那你可能需要先了解一些面向对象语言的一些基本特征，在头脑里头形成一个基本的面向对象的概念，这样有助于你更容易的学习Python的面向对象编程。

接下来我们先来简单的了解下面向对象的一些基本特征。

## 1.面向对象技术简介

类(Class): 用来描述具有相同的属性和方法的对象的集合。它定义了该集合中每个对象所共有的属性和方法。对象是类的实例。

类变量：类变量在整个实例化的对象中是公用的。类变量定义在类中且在函数体之外。类变量通常不作为实例变量使用。

数据成员：类变量或者实例变量用于处理类及其实例对象的相关的数据。

方法重写：如果从父类继承的方法不能满足子类的需求，可以对其进行改写，这个过程叫方法的覆盖（override），也称为方法的重写。

实例变量：定义在方法中的变量，只作用于当前实例的类。

继承：即一个派生类（derived class）继承基类（base
class）的字段和方法。继承也允许把一个派生类的对象作为一个基类对象对待。例如，有这样一个设计：一个Dog类型的对象派生自Animal类，这是模拟"是一个（is-a）"关系（例图，Dog是一个Animal）。

实例化：创建一个类的实例，类的具体对象。

方法：类中定义的函数。

对象：通过类定义的数据结构实例。对象包括两个数据成员（类变量和实例变量）和方法。

和其它编程语言相比，Python
在尽可能不增加新的语法和语义的情况下加入了类机制。

Python中的类提供了面向对象编程的所有基本功能：类的继承机制允许多个基类，派生类可以覆盖基类中的任何方法，方法中可以调用基类中的同名方法。

对象可以包含任意数量和类型的数据。

## 2.类定义

语法格式如下：

class ClassName: \<statement-1\> . . . \<statement-N\>

类实例化后，可以使用其属性，实际上，创建一个类之后，可以通过类名访问其属性。

## 3.类对象

类对象支持两种操作：属性引用和实例化。属性引用使用和 Python
中所有的属性引用一样的标准语法：obj.name。

类对象创建后，类命名空间中所有的命名都是有效属性名。所以如果类定义是这样:

class MyClass:

"""一个简单的类实例"""

i = 12345

def f(self):

return 'hello world'

\# 实例化类

x = MyClass()

\# 访问类的属性和方法

print("MyClass 类的属性 i 为：", x.i)

print("MyClass 类的方法 f 输出为：", x.f())

运行结果：

MyClass 类的属性 i 为：

12345

MyClass 类的方法 f 输出为：

hello world

很多类都倾向于将对象创建为有初始状态的。因此类可能会定义一个名为
\_\_init\_\_() 的特殊方法（构造方法），像下面这样：

def \_\_init\_\_(self): self.data = \[\]

类定义了 \_\_init\_\_() 方法的话，类的实例化操作会自动调用
\_\_init\_\_() 方法。所以在下例中，可以这样创建一个新的实例:

当然， \_\_init\_\_() 方法可以有参数，参数通过 \_\_init\_\_()
传递到类的实例化操作上。例如:

class Complex:

def \_\_init\_\_(self, realpart, imagpart):

self.r = realpart

self.i = imagpart x = Complex(3.0, -4.5) print(x.r, x.i)

输出结果：3.0 -4.5

## 4.类的方法

在类地内部，使用 def 关键字来定义一个方法，与一般函数定义不同，类方法必须包含参数
self, 且为第一个参数，self 代表的是类的实例。

## 5.继承

Python
同样支持类的继承，如果一种语言不支持继承，类就没有什么意义。派生类的定义如下所示:

class DerivedClassName(BaseClassName1): \<statement-1\> . . .
\<statement-N\>

需要注意圆括号中基类的顺序，若是基类中有相同的方法名，而在子类使用时未指定，python从左至右搜索
即方法在子类中未找到时，从左到右查找基类中是否包含方法。

BaseClassName（示例中的基类名）必须与派生类定义在一个作用域内。除了类，还可以用表达式，基类定义在另一个模块中时这一点非常有用:

class DerivedClassName(modname.BaseClassName):

代码如下：

输出: 70 (60, 50)#类定义

class people:

\#定义基本属性

name = ' '

age = 0

\#定义私有属性,私有属性在类外部无法直接进行访问

\_\_weight = 0

\#定义构造方法

def \_\_init\_\_(self,n,a,w):

self.name = n

self.age = a

self.\_\_weight = w

def speak(self):

print("%s 说: 我 %d 岁。" %(self.name,self.age))

\#单继承示例

class student(people):

grade = ' '

def \_\_init\_\_(self,n,a,w,g):

\#调用父类的构函

people.\_\_init\_\_(self,n,a,w)

self.grade = g

\#覆写父类的方法

def speak(self):

print("%s 说: 我 %d 岁了，我在读 %d
年级"%(self.name,self.age,self.grade))

s = student('ken',10,60,3) s.speak()

运行结果：

ken 说: 我 10 岁了，我在读 3 年级

## 6.类属性与方法

**类的方法**

在类地内部，使用 def
关键字来定义一个方法，与一般函数定义不同，类方法必须包含参数 self，且为第一个参数，self 代表的是类的实例。

self 的名字并不是规定死的，也可以使用 this，但是最好还是按照约定是用 self。

**类的专有方法：**

- \_\_init\_\_ : 构造函数，在生成对象时调用

- \_\_del\_\_ : 析构函数，释放对象时使用

- \_\_repr\_\_ : 打印，转换

- \_\_setitem\_\_ : 按照索引赋值

- \_\_getitem\_\_: 按照索引获取值

- \_\_len\_\_: 获得长度

- \_\_cmp\_\_: 比较运算

- \_\_call\_\_: 函数调用

- \_\_add\_\_: 加运算

- \_\_sub\_\_: 减运算

- \_\_mul\_\_: 乘运算

- \_\_div\_\_: 除运算

- \_\_mod\_\_: 求余运算

- \_\_pow\_\_: 乘方

## 7.错误和异常

作为Python初学者，在刚学习Python编程时，经常会看到一些报错信息，在前面我们没有提及，这章节我们会专门介绍。

Python有两种错误很容易辨认：语法错误和异常。

**语法错误**

Python 的语法错误或者称之为解析错，是初学者经常碰到的，如下实例：

\>\>\>while True print('Hello world')

File "\<stdin\>", line 1, in ?

while True print('Hello world')

^

SyntaxError: invalid syntax

这个例子中，函数 print被检查到有错误，是它后面缺少了一个引号。

语法分析器指出了出错的一行，并且在最先找到的错误的位置标记了一个小小的箭头。

**异常**

即便Python程序的语法是正确的，在运行它的时候，也有可能发生错误。运行期检测到的错误被称为异常。

大多数的异常都不会被程序处理，都以错误信息的形式展现在这里:

\>\>\>10 \* (1/0)

Traceback (most recent call last):

File "\<stdin\>", line 1, in ? ZeroDivisionError: division by zero

\>\>\> 4 + spam\*3

Traceback (most recent call last):

File "\<stdin\>", line 1, in ? NameError: name 'spam' is not defined

\>\>\> '2' + 2

Traceback (most recent call last):

File "\<stdin\>", line 1, in ? TypeError: Can't convert 'int' object to
str implicitly

异常以不同的类型出现，这些类型都作为信息的一部分打印出来: 例子中的类型有
ZeroDivisionError，NameError 和 TypeError。

错误信息的前面部分显示了异常发生的上下文，并以调用栈的形式显示具体信息。

**异常处理**

让用户输入一个合法的整数，但是允许用户中断这个程序（使用 Control-C
或者操作系统提供的方法）。用户中断的信息会引发一个 KeyboardInterrupt
异常。

try语句按照如下方式工作；

- 首先，执行try子句（在关键字try和关键字except之间的语句）

- 如果没有异常发生，忽略except子句，try子句执行后结束。

- 如果在执行try子句的过程中发生了异常，那么try子句余下的部分将被忽略。如果异常的类型和
  except 之后的名称相符，那么对应的except子句将被执行。最后执行 try
  语句之后的代码。

- 如果一个异常没有与任何的except匹配，那么这个异常将会传递给上层的try中。

一个 try
语句可能包含多个except子句，分别来处理不同的特定的异常。最多只有一个分支会被执行。处理程序将只针对对应的try子句中的异常进行处理，而不是其他的
try
的处理程序中的异常。一个except子句可以同时处理多个异常，这些异常将被放在一个括号里成为一个元组。

例如:

except (RuntimeError, TypeError, NameError):

pass

最后一个except子句可以忽略异常的名称，它将被当作通配符使用。你可以使用这种方法打印一个错误信息，然后再次把异常抛出。

import sys

try:

f = open('myfile.txt')

s = f.readline()

i = int(s.strip())except OSError as err:

print("OS error: {0}".format(err))except ValueError:

print("Could not convert data to an integer.")except:

print("Unexpected error:", sys.exc_info()\[0\])

raise

try except
语句还有一个可选的else子句，如果使用这个子句，那么必须放在所有的except子句之后。这个子句将在try子句没有发生任何异常的时候执行。例如:

for arg in sys.argv\[1:\]:

try:

f = open(arg, 'r')

except IOError:

print('cannot open', arg)

else:

print(arg, 'has', len(f.readlines()), 'lines')

f.close()

使用 else 子句比把所有的语句都放在 try
子句里面要好，这样可以避免一些意想不到的、而except又没有捕获的异常。

异常处理并不仅仅处理那些直接发生在try子句中的异常，而且还能处理子句中调用的函数（甚至间接调用的函数）里抛出的异常。

例如:

\>\>\> def this_fails():

x = 1/0

\>\>\> try:

this_fails()

except ZeroDivisionError as err:

print('Handling run-time error:', err)

Handling run-time error: int division or modulo by zero

**抛出异常**

Python 使用 raise 语句抛出一个指定的异常。例如:

\>\>\> raise NameError('HiThere')Traceback (most recent call last):

File "\<stdin\>", line 1, in ?NameError: HiThere

raise
唯一的一个参数指定了要被抛出的异常。它必须是一个异常的实例或者是异常的类（也就是
Exception 的子类）。

如果你只想知道这是否抛出了一个异常，并不想去处理它，那么一个简单的 raise
语句就可以再次把它抛出。

\>\>\> try:

raise NameError('HiThere')

except NameError:

print('An exception flew by!')

raise

An exception flew by!Traceback (most recent call last):

File "\<stdin\>", line 2, in ?NameError: HiThere

