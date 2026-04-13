# 第二章．Python 基本数据类型

> 所属部分：第二部分 Python教程


## 1.变量赋值与运算

Python
中的变量不需要声明。我们可以用等号（=）用来给变量赋值。等号（=）左边是一个变量名,等号（=）右边是存储在变量中的值。例如：

counter = 100 \# 整型变量

miles = 1000.0 \# 浮点型变量

name = "TensorFlow" \# 字符串

print (counter)

100

print (miles)

1000

print (name)

TensorFlow

Python允许你同时为多个变量赋值。例如：

a = b = c = 1

**Python语言支持以下类型的运算符:**

- [算术运算符](http://www.runoob.com/python3/python3-basic-operators.html#ysf1)

- [比较（关系）运算符](http://www.runoob.com/python3/python3-basic-operators.html#ysf2)

- [赋值运算符](http://www.runoob.com/python3/python3-basic-operators.html#ysf3)

- [逻辑运算符](http://www.runoob.com/python3/python3-basic-operators.html#ysf4)

- [位运算符](http://www.runoob.com/python3/python3-basic-operators.html#ysf5)

- [成员运算符](http://www.runoob.com/python3/python3-basic-operators.html#ysf6)

- [身份运算符](http://www.runoob.com/python3/python3-basic-operators.html#ysf7)

代码如下：

a = 21

b = 10

c = 0

c = a + b

print ("1 - c 的值为：", c)

c = a - b

print ("2 - c 的值为：", c)

c = a \* b

print ("3 - c 的值为：", c)

c = a / b

print ("4 - c 的值为：", c)

c = a % b

print ("5 - c 的值为：", c) \# 修改变量 a 、b 、c

a = 2 b = 3 c = a\*\*b

print ("6 - c 的值为：", c)

a = 10 b = 5 c = a//b

print ("7 - c 的值为：", c)

比较运算符代码：

a = 21

b = 10

c = 0

if ( a == b ):

print ("1 - a 等于 b")

else:

print ("1 - a 不等于 b")

if ( a != b ):

print ("2 - a 不等于 b")

else:

print ("2 - a 等于 b")

if ( a \< b ):

print ("3 - a 小于 b")

else:

print ("3 - a 大于等于 b")

if ( a \> b ):

print ("4 - a 大于 b")

else:

print ("4 - a 小于等于 b")

\# 修改变量 a 和 b 的值

a = 5;

b = 20;

if ( a \<= b ):

print ("5 - a 小于等于 b")

else:

print ("5 - a 大于 b")

if ( b \>= a ):

print ("6 - b 大于等于 a")

else:

print ("6 - b 小于 a")

Python语言支持逻辑运算符如表2.1所示：

|  |  |  |  |
|:---|:---|:---|:---|
|  | 逻辑表达式 | 描述 | 实例 |
| and | x and y | 布尔"与" - 如果 x 为 False，x and y 返回 False，否则它返回 y 的计算值。 | (a and b) 返回 20。 |
| or | x or y | 布尔"或" - 如果 x 是 True，它返回 x 的值，否则它返回 y 的计算值。 | (a or b) 返回 10。 |
| not | not x | 布尔"非" - 如果 x 为 True，返回 False 。如果 x 为 False，它返回 True。 | not(a and b)返回false |

表2.1 逻辑运算符

## 2.标准数据类型

Python3 中有六个标准的数据类型，分别是：

- Number（数字）

- String（字符串）

- List（列表）

- Tuple（元组）

- Sets（集合）

- Dictionary（字典）

Python3 的六个标准数据类型中：

- 不可变数据（四个）：Number（数字）、String（字符串）、Tuple（元组）、Sets（集合）；

- 可变数据（两个）：List（列表）、Dictionary（字典）。

## 3.Number（数字）

Python
数字数据类型用于存储数值。数据类型是不允许改变的,这就意味着如果改变数字数据类型的值，将重新分配内存空间。

Python 支持三种不同的数值类型：

整型(Int) -
通常被称为是整型或整数，是正或负整数，不带小数点。浮点型(float) -
浮点型由整数部分与小数部分组成，浮点型也可以使用科学计数法表示（2.5e2 =
2.5 x 102 = 250）

复数( (complex)) - 复数由实数部分和虚数部分构成，可以用a +
bj,或者complex(a,b)表示， 复数的实部a和虚部b都是浮点型。

Python支持复数，复数由实数部分和虚数部分构成，可以用a +
bj,或者complex(a,b)表示， 复数的实部a和虚部b都是浮点型。

**Python 数字类型转换**

有时候，我们需要对数据内置的类型进行转换，数据类型的转换，你只需要将数据类型作为函数名即可，如表2.3所示。

|  |  |
|----|----|
| 函数 | 功能 |
| int(x)  | 将x转换为一个整数。 |
| float(x) | 将x转换到一个浮点数。 |
| complex(x) | 将x转换到一个复数，实数部分为 x，虚数部分为 0。 |
| complex(x, y) | 将 x 和 y 转换到一个复数，实数部分为 x，虚数部分为 y。（x 和 y 是数字表达式。） |

表2.3 数字类型

**Python 数字运算**

Python
解释器可以作为一个简单的计算器，您可以在解释器里输入一个表达式，它将输出表达式的值。

表达式的语法很直白： +, -, \* 和 / 和其它语言（如Pascal或C）里一样。

在整数除法中，除法（/）总是返回一个浮点数，如果只想得到整数的结果，丢弃可能的分数部分，可以使用运算符 // 。

等号（=）用于给变量赋值。赋值之后，除了下一个提示符，解释器不会显示任何结果。

Python 可以使用 \*\* 操作来进行幂运算。

变量在使用前必须先"定义"（即赋予变量一个值），否则会出现错误。

**数学函数**

[abs(x)](http://www.runoob.com/python3/python3-func-number-abs.html)：返回绝对值。

[exp(x)](http://www.runoob.com/python3/python3-func-number-exp.html)：返回e的x次幂。

[max(x1,
x2,...)](http://www.runoob.com/python3/python3-func-number-max.html)：返回最大值。

[min(x1,
x2,...)](http://www.runoob.com/python3/python3-func-number-max.html)：返回最小值。

[pow(x,
y)](http://www.runoob.com/python3/python3-func-number-pow.html)：返回x\*\*y的值。

[sqrt(x)](http://www.runoob.com/python3/python3-func-number-sqrt.html)：返回x的平方根。

## 4.String（字符串）

Python中的字符串用单引号(')或双引号(")括起来，同时使用反斜杠(\\转义特殊字符。

字符串截取索引值以 0 为开始值，-1 为从末尾的开始位置。加号 (+)
是字符串的连接符， 星号 (\*)
表示复制当前字符串，紧跟的数字为复制的次数。

实例代码：

var1 = 'Hello World!'

var2 = "Google"

print ("var1\[0\]: ", var1\[0\])

print ("var2\[1:5\]: ", var2\[1:5\]

运行结果：

var1\[0\]: H

var2\[1:5\]: oogle

## 5.List（列表）

List（列表） 是 Python
中使用最频繁的数据类型。处处皆列表。列表可以完成大多数集合类的数据结构实现。列表中元素的类型可以不相同，它支持数字，字符串甚至可以包含列表（所谓嵌套）。

列表是写在方括号(\[\])之间、用逗号分隔开的元素列表。和字符串一样，列表同样可以被索引和截取，列表被截取后返回一个包含所需元素的新列表。

> 列表截取的语法格式为：

**变量\[头下标:尾下标\]**

索引值以 0 为开始值，-1 为从末尾的开始位置。

加号（+）是列表连接运算符，星号（\*）是重复操作。

**访问列表中的值**

Python 访问子字符串，可以使用方括号来截取字符串，如下实例：

list1 = \['Google', 'TensorFlow', 1997, 2000\];

list2 = \[1, 2, 3, 4, 5, 6, 7 \];

print ("list1\[0\]: ", list1\[0\])

print ("list2\[1:5\]: ", list2\[1:5\])

运行结果：

list1\[0\]: Google

list2\[1:5\]: \[2, 3, 4, 5\]

与Python字符串不一样的是，列表中的元素是可以改变的：

list = \['Google', 'TensorFlow', 1997, 2000\]

print ("第三个元素为 : ", list\[2\])

list\[2\] = 2001

print ("更新后的第三个元素为 : ", list\[2\])

运行结果：

第三个元素为 : 1997

更新后的第三个元素为 : 2001

List内置了有很多方法，例如append()、pop()等等，详情见表2.5所示。

注意：

1、List写在方括号之间，元素用逗号隔开。

2、和字符串一样，list可以被索引和切片。

3、List可以使用+操作符进行拼接。

4、List中的元素是可以改变的。

|  |  |
|----|----|
| 函数 | 功能 |
| [len(list)](http://www.runoob.com/python3/python3-att-list-len.html) | 列表元素个数 |
| [list.append(obj)](http://www.runoob.com/python3/python3-att-list-append.html) | 在列表末尾添加新的对象 |
| [list.pop(obj=list\[-1\])](http://www.runoob.com/python3/python3-att-list-pop.html) | 移除列表中的一个元素（默认最后一个元素），并且返回该元素的值 |
| [list.remove(obj)](http://www.runoob.com/python3/python3-att-list-remove.html) | 移除列表中某个值的第一个匹配项 |
| [list.sort(\[func\])](http://www.runoob.com/python3/python3-att-list-sort.html) | 对原列表进行排序 |
| [list.reverse()](http://www.runoob.com/python3/python3-att-list-reverse.html) | 反向列表中元素 |

表2.5 list方法

## 6.Tuple（元组）

元组（tuple）与列表类似，不同之处在于元组的元素不能修改元组写在小括号 () 里，元素之间用逗号隔开。tuple的元素不可改变，但它可以包含可变的对象，比如list列表。元组中的元素类型也可以不相同：

\>\>\>tup1 = ('Google', 'TensorFlow', 1997, 2000);

\>\>\> tup2 = (1, 2, 3, 4, 5 );

\>\>\> tup3 = "a", "b", "c", "d"; \# 不需要括号也可以

\>\>\> type(tup3)

\<class 'tuple'\>

注意：

1、与字符串一样，元组的元素不能修改。

2、元组也可以被索引和切片，方法一样。

3、注意构造包含0或1个元素的元组的特殊语法规则。

4、元组也可以使用+操作符进行拼接。

## 7.Dictionary（字典）

字典（dictionary）是Python中另一个非常有用的内置数据类型。

列表是有序的对象集合，字典是无序的对象集合。两者之间的区别在于：字典当中的元素是通过键来存取的，而不是通过偏移存取。

字典是一种映射类型，字典用"{ }"标识，它是一个无序的键(key) :
值(value)对集合。

键(key)必须使用不可变类型。在同一个字典中，键(key)必须是唯一的。

dict = {'Name': 'TensorFlow', 'Age': 7, 'Class': 'First'}

print ("dict\['Name'\]: ", dict\['Name'\])

print ("dict\['Age'\]: ", dict\['Age'\])

字典值可以是任何的 python
对象，既可以是标准的对象，也可以是用户定义的，但键不行。

两个重要的点需要记住：

1）不允许同一个键出现两次。创建时如果同一个键被赋值两次，后一个值会被记住，

2）键必须不可变，所以可以用数字，字符串或元组充当，而用列表就不行

**字典内置函数&方法**

|  |  |
|----|----|
| 函数 | 功能 |
| len(dict) | 计算字典元素个数，即键的总数。 |
| [radiansdict.clear()](http://www.runoob.com/python3/python3-att-dictionary-clear.html) | 删除字典内所有元素 |
| [radiansdict.fromkeys ()](http://www.runoob.com/python3/python3-att-dictionary-fromkeys.html) | 创建一个新字典，以序列seq中元素做字典的键，val为字典所有键对应的初始值 |
| [radiansdict.get(key, default=None)](http://www.runoob.com/python3/python3-att-dictionary-get.html) | 返回指定键的值，如果值不在字典中返回default值 |
| [radiansdict.items()](http://www.runoob.com/python3/python3-att-dictionary-items.html) | 以列表返回可遍历的(键, 值) 元组数组 |
| [radiansdict.setdefault(key, default=None)](http://www.runoob.com/python3/python3-att-dictionary-setdefault.html) | 和get()类似, 但如果键不存在于字典中，将会添加键并将值设为default |
| [pop(key\[,default\])](http://www.runoob.com/python3/python3-att-dictionary-pop.html) | 删除字典给定键 key 所对应的值，返回值为被删除的值。key值必须给出。 否则，返回default值 |

表2.7 字典内置方法和函数

## 8.扩展阅读：正则表达式

re.match函数

re.match
尝试从字符串的起始位置匹配一个模式，如果不是起始位置匹配成功的话，match()就返回none。

函数语法：

re.match(pattern, string, flags=0)

函数参数说明：

|  |  |
|----|----|
| 参数 | 描述 |
| pattern | 匹配的正则表达式 |
| string | 要匹配的字符串。 |
| flags | 标志位，用于控制正则表达式的匹配方式，如：是否区分大小写，多行匹配等等。 |

表2.8-1 re.match参数

匹配成功re.match方法返回一个匹配的对象，否则返回None。

可以使用group(num) 或 groups() 匹配对象函数来获取匹配表达式。

|  |  |
|----|----|
| 匹配对象方法 | 描述 |
| group(num=0) | 匹配的整个表达式的字符串，group() 可以一次输入多个组号，在这种情况下它将返回一个包含那些组所对应值的元组。 |
| groups() | 返回一个包含所有小组字符串的元组，从 1 到 所含的小组号。 |

表2.8-2 re.match匹配方法

re.search方法

re.search 扫描整个字符串并返回第一个成功的匹配。

函数语法：

re.search(pattern, string, flags=0)

函数参数说明：

|  |  |
|----|----|
| 参数 | 描述 |
| pattern | 匹配的正则表达式 |
| string | 要匹配的字符串。 |
| flags | 标志位，用于控制正则表达式的匹配方式，如：是否区分大小写，多行匹配等等。 |

表2.8-3 re.search参数

匹配成功re.search方法返回一个匹配的对象，否则返回None。

可以使用group(num) 或 groups() 匹配对象函数来获取匹配表达式。

|  |  |
|----|----|
| 匹配对象方法 | 描述 |
| group(num=0) | 匹配的整个表达式的字符串，group() 可以一次输入多个组号，在这种情况下它将返回一个包含那些组所对应值的元组。 |
| groups() | 返回一个包含所有小组字符串的元组，从 1 到 所含的小组号。 |

表2.8-4 re.resarch匹配方法

re.match与re.search的区别

re.match只匹配字符串的开始，如果字符串开始不符合正则表达式，则匹配失败，函数返回None；而re.search匹配整个字符串，直到找到一个匹配。

**检索和替换**

Python 的re模块提供了re.sub用于替换字符串中的匹配项。

语法：

re.sub(pattern, repl, string, count=0)

参数：

pattern : 正则中的模式字符串。

repl : 替换的字符串，也可为一个函数。

string : 要被查找替换的原始字符串。

count : 模式匹配后替换的最大次数，默认 0 表示替换所有的匹配。

compile 函数

compile 函数用于编译正则表达式，生成一个正则表达式（ Pattern ）对象，供
match() 和 search() 这两个函数使用。

语法格式为：

re.compile(pattern\[, flags\])

参数：

pattern : 一个字符串形式的正则表达式

flags 可选，表示匹配模式，比如忽略大小写，多行模式等，具体参数为：

re.I 忽略大小写

re.L 表示特殊字符集 \w, \W, \b, \B, \s, \S 依赖于当前环境

re.M 多行模式

re.S 即为' . '并且包括换行符在内的任意字符（' . '不包括换行符）

re.U 表示特殊字符集 \w, \W, \b, \B, \d, \D, \s, \S 依赖于 Unicode
字符属性数据库

re.X 为了增加可读性，忽略空格和' \# '后面的注释。

group(\[group1,
…\]) 方法用于获得一个或多个分组匹配的字符串，当要获得整个匹配的子串时，可直接使用 group()或 group(0)；

start(\[group\]) 方法用于获取分组匹配的子串在整个字符串中的起始位置（子串第一个字符的索引），参数默认值为
0；

end(\[group\]) 方法用于获取分组匹配的子串在整个字符串中的结束位置（子串最后一个字符的索引+1），参数默认值为
0；

span(\[group\]) 方法返回 (start(group), end(group))。

findall

在字符串中找到正则表达式所匹配的所有子串，并返回一个列表，如果没有找到匹配的，则返回空列表。

注意： match 和 search 是匹配一次 findall 匹配所有。

语法格式为：

findall(string\[, pos\[, endpos\]\])

参数：

string 待匹配的字符串。

pos 可选参数，指定字符串的起始位置，默认为 0。

endpos 可选参数，指定字符串的结束位置，默认为字符串的长度。

re.finditer

和 findall
类似，在字符串中找到正则表达式所匹配的所有子串，并把它们作为一个迭代器返回。

re.finditer(pattern, string, flags=0)

参数：

|         |                                                            |
|---------|------------------------------------------------------------|
| 参数    | 描述                                                       |
| pattern | 匹配的正则表达式                                           |
| string  | 要匹配的字符串。                                           |
| flags   | 标志位，用于控制正则表达式的匹配方式，如：是否区分大小写， |

表2.8-5 re.finditer参数

re.split

split 方法按照能够匹配的子串将字符串分割后返回列表，它的使用形式如下：

re.split(pattern, string\[, maxsplit=0, flags=0\])

参数：

|  |  |
|----|----|
| 参数 | 描述 |
| pattern | 匹配的正则表达式 |
| string | 要匹配的字符串。 |
| maxsplit | 分隔次数，maxsplit=1 分隔一次，默认为 0，不限制次数。 |
| flags | 标志位，用于控制正则表达式的匹配方式，如：是否区分大小写，多行匹配等等。 |

表2.8-6 re.finditer匹配方法

正则表达式对象

re.RegexObject

re.compile() 返回 RegexObject 对象。

re.MatchObject

group() 返回被 RE 匹配的字符串。

start() 返回匹配开始的位置

end() 返回匹配结束的位置

span() 返回一个元组包含匹配 (开始,结束) 的位置

**正则表达式修饰符 - 可选标志**

正则表达式可以包含一些可选标志修饰符来控制匹配的模式。修饰符被指定为一个可选的标志。多个标志可以通过按位
OR(\|) 它们来指定。如 re.I \| re.M 被设置成 I 和 M 标志：

|      |                                                                |
|------|----------------------------------------------------------------|
|      | 描述                                                           |
| re.I | 使匹配对大小写不敏感                                           |
| re.L | 做本地化识别（locale-aware）匹配                               |
| re.M | 多行匹配，影响 ^ 和 \$                                         |
| re.S | 使 . 匹配包括换行在内的所有字符                                |
| re.U | 根据Unicode字符集解析字符。这个标志影响 \w, \W, \b, \B.        |
| re.X | 该标志通过给予你更灵活的格式以便你将正则表达式写得更易于理解。 |

表2.8-7 修饰符

**正则表达式模式**

模式字符串使用特殊的语法来表示一个正则表达式：

字母和数字表示他们自身。一个正则表达式模式中的字母和数字匹配同样的字符串。多数字母和数字前加一个反斜杠时会拥有不同的含义。标点符号只有被转义时才匹配自身，否则它们表示特殊的含义。反斜杠本身需要使用反斜杠转义。由于正则表达式通常都包含反斜杠，所以你最好使用原始字符串来表示它们。模式元素(如 r'\t'，等价于 \\t )匹配相应的特殊字符。

下表列出了正则表达式模式语法中的特殊元素。如果你使用模式的同时提供了可选的标志参数，某些模式元素的含义会改变。

|  |  |
|----|----|
| 模式 | 描述 |
| ^ | 匹配字符串的开头 |
| \$ | 匹配字符串的末尾。 |
| . | 匹配任意字符，除了换行符，当re.DOTALL标记被指定时，则可以匹配包括换行符的任意字符。 |
| \[...\] | 用来表示一组字符,单独列出：\[amk\] 匹配 'a'，'m'或'k' |
| \[^...\] | 不在\[\]中的字符：\[^abc\] 匹配除了a,b,c之外的字符。 |
| re\* | 匹配0个或多个的表达式。 |
| re+ | 匹配1个或多个的表达式。 |
| re? | 匹配0个或1个由前面的正则表达式定义的片段，非贪婪方式 |
| re{ n} | 匹配n个前面表达式。例如，"o{2}"不能匹配"Bob"中的"o"，但是能匹配"food"中的两个o。 |
| re{ n,} | 精确匹配n个前面表达式。例如，"o{2,}"不能匹配"Bob"中的"o"，但能匹配"foooood"中的所有o。"o{1,}"等价于"o+"。"o{0,}"则等价于"o\*"。 |
| re{ n, m} | 匹配 n 到 m 次由前面的正则表达式定义的片段，贪婪方式 |
| a\| b | 匹配a或b |
| (re) | G匹配括号内的表达式，也表示一个组 |
| (?imx) | 正则表达式包含三种可选标志：i, m, 或 x 。只影响括号中的区域。 |
| (?-imx) | 正则表达式关闭 i, m, 或 x 可选标志。只影响括号中的区域。 |
| (?: re) | 类似 (...), 但是不表示一个组 |
| (?imx: re) | 在括号中使用i, m, 或 x 可选标志 |
| (?-imx: re) | 在括号中不使用i, m, 或 x 可选标志 |
| (?#...) | 注释. |
| (?= re) | 前向肯定界定符。如果所含正则表达式，以 ... 表示，在当前位置成功匹配时成功，否则失败。但一旦所含表达式已经尝试，匹配引擎根本没有提高；模式的剩余部分还要尝试界定符的右边。 |
| (?! re) | 前向否定界定符。与肯定界定符相反；当所含表达式不能在字符串当前位置匹配时成功。 |
| (?\> re) | 匹配的独立模式，省去回溯。 |
| \w | 匹配数字字母下划线 |
| \W | 匹配非数字字母下划线 |
| \s | 匹配任意空白字符，等价于 \[\t\n\r\f\]。 |
| \S | 匹配任意非空字符 |
| \d | 匹配任意数字，等价于 \[0-9\]。 |
| \D | 匹配任意非数字 |
| \A | 匹配字符串开始 |
| \Z | 匹配字符串结束，如果是存在换行，只匹配到换行前的结束字符串。 |
| \z | 匹配字符串结束 |
| \G | 匹配最后匹配完成的位置。 |
| \b | 匹配一个单词边界，也就是指单词和空格间的位置。例如， 'er\b' 可以匹配"never" 中的 'er'，但不能匹配 "verb" 中的 'er'。 |
| \B | 匹配非单词边界。'er\B' 能匹配 "verb" 中的 'er'，但不能匹配 "never" 中的 'er'。 |
| \n, \t, 等。 | 匹配一个换行符。匹配一个制表符, 等 |
| \1...\9 | 匹配第n个分组的内容。 |
| \10 | 匹配第n个分组的内容，如果它经匹配。否则指的是八进制字符码的表达式。 |

表2.8-8 正则表达式模式

字符类

|               |                                     |
|---------------|-------------------------------------|
| 实例          | 描述                                |
| \[Pp\]ython   | 匹配 "Python" 或 "python"           |
| rub\[ye\]     | 匹配 "ruby" 或 "rube"               |
| \[aeiou\]     | 匹配中括号内的任意一个字母          |
| \[0-9\]       | 匹配任何数字。类似于 \[0123456789\] |
| \[a-z\]       | 匹配任何小写字母                    |
| \[A-Z\]       | 匹配任何大写字母                    |
| \[a-zA-Z0-9\] | 匹配任何字母及数字                  |
| \[^aeiou\]    | 除了aeiou字母以外的所有字符         |
| \[^0-9\]      | 匹配除了数字外的字符                |

表2.8-9字符类

特殊字符类

|  |  |
|----|----|
| 实例 | 描述 |
| \n | 匹配除 "\n" 之外的任何单个字符。要匹配包括 '\n' 在内的任何字符，请使用象 '\[.\n\]' 的模式。 |
| \d | 匹配一个数字字符。等价于 \[0-9\]。 |
| \D | 匹配一个非数字字符。等价于 \[^0-9\]。 |
| \s | 匹配任何空白字符，包括空格、制表符、换页符等等。等价于 \[ \f\n\r\t\v\]。 |
| \S | 匹配任何非空白字符。等价于 \[^ \f\n\r\t\v\]。 |
| \w | 匹配包括下划线的任何单词字符。等价于'\[A-Za-z0-9\_\]'。 |
| \W | 匹配任何非单词字符。等价于 '\[^A-Za-z0-9\_\]'。 |

表2.8-10 特殊字符类

