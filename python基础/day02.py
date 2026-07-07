# 条件判断: if-elif-else语句
age = int(input("请输入年龄")) #int()函数进行类型转换，将字符串转换为整数
if age>= 18:
  print("成年人")
elif age>= 12:
  print("青少年")
else:
  print("未成年人")

# 模式匹配: match-句句
season = input("输入现在的季节：")
match season:
  case '春':
    print("春天")
  case '夏':
    print("夏天")
  case '秋':
    print("秋天")
  case '冬':
    print("冬天")
  case _: # _表示任意值，用于匹配其他情况
    print("输入错误")
# 复杂模式匹配
age = int(input("请输入年龄"))
match age:
  case x if x >= 18:
    print("成年人")
  case 17 | 16 |15|14|13|12|11:
    print("其他青少年")
  case 10:
    print("10岁青少年")
  case _:
    print("未成年人")
# 匹配列表
computer=['cpu','内存','硬盘','显卡']
match computer:
  case ['cpu']:
    print("cpu")
  case ['内存']:
    print("内存")
  case ['cpu',file1,*file2]: # *表示匹配任意数量的元素
    print(file1)
    print(file2)
    print("完整电脑")
  case _:
    print("其他")

# 循环
# for...in...循环
k =0;
for i in range(101): # range()函数：生成一个从0开始的整数序列，不包含101
  k = k + i
print(k)
# while...循环
while k> 100:
  if k%3 ==0:
    break # 跳出循环
   # continue # 跳过当前循环，继续下一次循环
  k=k//2 # //表示整除，返回商的整数部分，向下取整
  print(k)

# dict字典: 无序集合，每个元素都是键值对，键是唯一的，值可以是任意类型
# 哈希存储：根据key快速定位到对应的value，时间复杂度为O(1)，空间复杂度为O(n)，n为元素数量
d = {'name':'张三','age':18,'gender':'male'} # 根据key访问value
print(d)
print(d['name'])
print(d['age'])
print(d['gender'])
d['name'] = 'lj'
print(d)
print(d['name'])
# 判断key是否存在
print('name' in d)
print(d.get('names',False)) # get()函数：根据key获取value，如果key不存在，返回默认值
# 删除key-value对
d.pop('age')
print(d)
# set集合: 无序集合，不存放键值对，每个元素都是唯一的，不能重复
s = set([1,1,11,2,4,3,5,4,9])
print(s)
s.add(10)
s.remove(11)
print(s)
t ={1,2,3}
x= {(1,23,2),(4,5,6),(1,2,3),(1,23,4)}
print(x)

print(t & s)
print(t | s) 

# 函数
# 抽象:不关心具体实现，只关心函数的功能
aa = min #变量aa指向min函数的内存地址，aa()可以调用min函数
print(aa(1,2,3))
abs(-11)
print(max(2,2.2,8))
help(abs)
# 数据类型转化函数: int()、float()、str()
print(type(str(1)))
# 函数定义
def my_abs(x):
  if x>=0:
    return x
  else:
    return -x
print(my_abs(-12))
# 空函数
def nop():
  pass
print(nop())
# 参数检查
def my_big(x,y):
  if not isinstance(x,(int,float)) : # isinstance()函数：判断x是否是int或float类型的实例
    if not isinstance(y,(int,float)):
      raise TypeError("x and y must be int or float") # 抛出异常，提示用户输入错误
    else:
      raise TypeError("x must be int or float")
  if not isinstance(y,(int,float)):
    raise TypeError("y must be int or float")
  if x>y:
    return x
  else:
    return y
my_big(1,11)
# 返回多个值
def move(x,y):
  return x+1,x*y*2
t = move(1,2) #这里返回的是一个元组，包含2个元素
a1,a2 = t
print(a1)
print(a2)
print(t)
# 默认参数
def power(x,n=2):
  t =1
  for i in range(n):
    t = t*x
  return t
print(power(2))
print(power(2,3))
#可变参数
def add(*args):
  s = 0
  for i in args:
    s = s + i
  return s
print(add(1,2,3,4,5))
print(add(1,2,3,4,5,6,7,8,9,10))
# 关键字参数
def pr(a,b,**kwargs): # **kwargs表示接收任意数量的键值对
  print("a=",a,"b=",b,"kwargs=",kwargs)
pr(1,2,name="张三",age=18)
#命名关键字参数
def calc(a,b,*,c,d): # *表示a和b是必填参数，c和d是命名关键字参数
  print(a,b,c,d)
calc(1,2,c=3,d=4)
# *args是可变参数，args接收的是一个tuple；
# **kw是关键字参数，kw接收的是一个dict。
# 递归函数
def move(n,a,b,c):
  if n == 1:
    print(a,'-->',c)
  else:
    move(n-1,a,c,b)
    print(a,'-->',c)
    move(n-1,c,a,b)
move(3,'A','B','C')