# python解释器

# 命令行模式：python xx.py(执行某个python文件中的代码)
# 交互式模式：python(进入python解释器，可以输入python代码，实时执行)

# 输出：print()函数
print("你好","世界","python") # 输出多个字符串，用空格隔开
print(100+300) # 输出数值
# print("张俊豪"+100) # 字符串和数值不能直接拼接

# 输入：input()函数
name = input("请输入你的姓名：") # 用变量接收用户输入的姓名
print("你好，"+name+"！")

# python的语言规范
# 1. 缩进：python要求代码缩进，通常使用4个空格或1个制表符表示一个缩进级别
# 2. 注释：#开头的行是注释，不会被解释器执行
# 3. 变量名：只能包含字母、数字和下划线，不能以数字开头
# 4. 类名：首字母大写，每个单词的首字母也大写
# 5. 函数名：小写字母，每个单词的首字母也小写

# python数据类型
# 整数：int
print(1000 == 10_0_0) # 整数可以用_分隔，方便阅读
print(0x110 == 272) # 0x开头可以表示16进制整数、
# 浮点数：float
print(10.0 == 10) # 浮点数可以省略小数部分
print(10.0 == 1e1) # 浮点数可以使用科学计数法表示
# 字符串：str,以单引号或双引号括起来
print("I\'m a \"student\".") # \转义字符
# 布尔值：bool，可以用and、or、not表示逻辑运算
print(True or False) # True
# 空值：None
print(None == None) # True
print(None == 0) # False

# 变量：可以存储数据的容器
# python变量是动态类型，不需要声明类型，直接赋值即可；与之对应的是静态类型语言，需要先声明变量的类型，再赋值；
a = 100 # 赋值语句; python解释器在内存中创建100这个数值，在内存中创建变量a并将其指向100这个数值的内存地址
b = a
a = 300 
print(b)

# 常量：不能改变的数值
PI = 3.1415926
print(PI)
# 常量的定义：用大写字母表示，通常用下划线分隔单词

n = 123
f = 456.789
s1 = 'Hello, world'
s2 = 'Hello, \'Adam\''
s3 = r'Hello, "Bart"' # r字符串：不转义特殊字符，直接输出原始字符串
s4 = r'''Hello,
Bob!'''
print(s3)
print(s4)

# 字符编码
# 1. ASCII编码：每个字符对应一个8位二进制数，0-127
# 2. Unicode编码：每个字符对应一个32位二进制数，0-65535
# 3. UTF-8编码：可变长度编码，根据字符的Unicode值，使用1-4个字节表示一个字符
# 4. GBK编码：每个字符对应一个20-65535

# python字符编码
print(ord('1')) # ord()函数：返回字符的Unicode编码
print(chr(49)) # chr()函数：返回Unicode编码对应的字符
print(chr(33211))
print('\u2212') # \u开头的字符串表示Unicode编码
x = b'hello' # 字节字符串：每个字符对应一个字节，每个字节用2进制表示，0-255
y = 'hello'
print(y.encode('utf-8')) # encode()函数：将字符串编码为UTF-8字节字符串
print(x.decode('utf-8')) # decode()函数：将UTF-8字节字符串解码为字符串，可用于处理网络传输的UTF-8编码字符串

print(len(y)) # len()函数：返回字符串的长度，即字符的数量

# 格式化
# 占位符：%d、%f、%s、%s、%x
print("你好,%s" % name)
print("你好{0}，今天工作完成了{1}个任务".format(name, 100)) # format()函数：将占位符替换为实际值
r = 1
s = 2.2 * 3 ** 2
print(f'高为{r},面积是{s:.3f}') # f字符串：格式化输出，.3f表示保留3位小数

s1 = 72
s2 = 85
print('%3.1f%%' % ((s2-s1)/s1*100)) 

# 其他数据类型
# 1. 列表：list，用方括号括起来，每个元素之间用逗号隔开;有序集合
classmates = ['雷娇','张俊豪','王鑫']
print(len(classmates))
print(classmates[0]) # 索引访问
print(classmates[-1]) # 负索引访问：从后往前数，-1表示最后一个元素
classmates.append('曹众') # append()函数：在列表末尾添加一个元素
classmates.insert(0,'林一') # insert()函数：在指定索引位置插入一个元素
classmates.pop() # pop()函数：删除列表末尾的元素
c  = classmates.pop(-1) # 删除指定位置元素
print(c)
print(classmates)

# 2. 元组：tuple，用小括号括起来，每个元素之间用逗号隔开;有序集合，不能修改
phones = ('苹果','华为','小米')

print(phones)