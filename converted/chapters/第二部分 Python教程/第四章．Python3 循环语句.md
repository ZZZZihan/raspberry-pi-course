# 第四章．Python3 循环语句

> 所属部分：第二部分 Python教程


本章节将为大家介绍Python循环语句的使用。Python中的循环语句有 for 和
while。Python循环语句的控制结构图如下所示：

> <img src="../../media/image196.png"
> style="width:3.40395in;height:2.73502in"
> alt="http://www.runoob.com/wp-content/uploads/2014/05/while_loop_1.png" />

图4.0 循环图示

## 1.while 循环

Python中while语句的一般形式：

while判断条件：

语句

同样需要注意冒号和缩进。另外，在Python中没有do..while循环。

以下实例使用了 while 来计算 1 到 100 的总和：

n = 100

sum = 0

counter = 1

while counter \<= n:

sum = sum + counter

counter += 1

print("1 到 %d 之和为: %d" % (n,sum))

运行结果：

1 到 100 之和为: 5050

## 2.for 语句

Python for循环可以遍历任何序列的项目，如一个列表或者一个字符串。

for循环的一般格式如下：

for \<variable\> in \<sequence\>:

\<statements\>

else:

\<statements\>

循环实例：

\>\>\>languages = \["C", "C++", "Perl", "Python"\]

\>\>\> for x in languages:

... print (x)

运行结果：

C

C++

Perl

Python

以下 for 实例中使用了 break 语句，break 语句用于跳出当前循环体。

3.range()函数

如果你需要遍历数字序列，可以使用内置range()函数。它会生成数列，例如:

\>\>\>for i in range(5):

... print(i)

运行结果：

0

1

2

3

4

你也可以使用range指定区间的值：

\>\>\>for i in range(5,9) :

print(i)

运行结果：

5

6

7

8

也可以使range以指定数字开始并指定不同的增量(甚至可以是负数，有时这也叫做'步长'):

## 4.break和continue语句及循环中的else子句

break 语句可以跳出 for 和 while 的循环体。如果你从 for 或 while
循环中终止，任何对应的循环 else 块将不执行。 实例代码：

continue语句被用来告诉Python跳过当前循环块中的剩余语句，然后继续进行下一轮循环。

for letter in 'balloon': \# 第一个实例

if letter == 'o':

break

print ('当前字母为 :', letter)

var = 10 \# 第二个实例

while var \> 0:

print ('当期变量值为 :', var)

var = var -1

if var == 5:

break

print ("Good bye!")

运行结果：

当前字母为 : b

当前字母为 : a

当前字母为 : l

当前字母为 : l

当期变量值为 : 10

当期变量值为 : 9

当期变量值为 : 8

当期变量值为 : 7

当期变量值为 : 6

Good bye!

循环语句可以有 else 子句，它在穷尽列表(以for循环)或条件变为 false
(以while循环)导致循环终止时被执行,但循环被break终止时不执行。

比如下面这个找质数的例子:

for n in range(2, 10):

for x in range(2, n):

if n % x == 0:

print(n, '等于', x, '\*', n//x)

break

else:

\# 循环中没有找到元素

print(n, ' 是质数')

运行结果：

2 是质数

3 是质数

4 等于 2 \* 2

5 是质数

6 等于 2 \* 3

7 是质数

8 等于 2 \* 4

9 等于 3 \* 3

