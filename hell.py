import math

# q=math.sqrt(3)
# print(q)
# s='HELLO WORLD'
# print(s[8]+" "+s[len(s)-1])
# b1=True
# b2=None
# print(type(b1))
# print(type(b2))

#计算BMI
# weight=float(input("请输入您的体重（kg）="))
# height=float(input("请输入您的体重（m）="))
# bmi=weight/(height*height)
# print("您的BMI指数为"+str(bmi))


# shopping_list=[]
# shopping_list.append("显示屏")
# shopping_list.append("键盘")
# print(shopping_list)
# shopping_list[1]="鼠标"
# print(shopping_list[0])
# price=[799,1024,365]
# sorted_price=sorted(price)
# print(sorted_price)
# print(max(price))
#字典
# contacts={("lily",23):1342456,("lily",35):1556747,("david",54):1566436}
# contacts["people1"]=198678753
# print(contacts)
# print(len(contacts))
# del contacts["people1"]
# print(("lily",23) in contacts)

#循环
# temperature_dict={"111":36.4,"112":37.1,"113":36.7,"114":38.6,"115":38.2}
# for staff_id,temperature in temperature_dict.items():
#     if temperature>38:
#         print("员工代码"+staff_id+" "+str(temperature))
# total=0
# for i in range(1,101,1):
#     total+=i
# print(total)
#三种循环
# list1=["你","好","吗"]
# for str in list1:
#     print(str)
# for i in range(len(list1)):
#     print(list1[i])
# i=0
# while i<len(list1):
#     print(list1[i])
#     i=i+1

# print("我是一个算平均值的程序")
# total=0
# num=0
# myinput=input("请输入一个数字，结束时输入q：")
# while myinput != "q" :
#     num=num+1
#     total=total+float(myinput)
#     myinput=input("请输入一个数字，结束时输入q:")
# print(total/num)

# contact=[("老余",54),("lily",19),("小刘",24)]
# for name,age in contact:
#     message="祝贺"+name+","+str(age)+"岁生日快乐"
#     print(message)
#     print("""福如东海，寿比南山
#    青山不老，万水长流""")

#format方法
#contact1=[("老余","蛇"),("lily","兔"),("小刘","虎")]
# for name1,age1 in contact1:
#   message_content="""
#   律回春渐，新元肇启
#   金{1}贺岁，欢乐祥瑞
#   给{0}及家人拜年啦
#   祝贺{1}年大吉""".format(name1,age1)
#   print(message_content)
 #也可以用关键字而不是位置来指定进行替换的对象，  .format（q=name1，y=age1）
 #或者直接用f
# for name1, age1 in contact1:
#   message_content=f"""
#   律回春渐，新元肇启
#   金{age1}贺岁，欢乐祥瑞
#   给{name1}及家人拜年啦
#   祝贺{age1}年大吉"""
#   print(message_content)

# gpa_dict={"小明":3.21,"小李":4.421,"小胡":2.67}
# for name,gpa in gpa_dict.items():
#   print("{0},您好，您的绩点为：{1:.2f}".format(name,gpa))
#{1:.2f}是指这边只保留两位小数

#定义自己的函数！！！
# def calculator(angel,radius):
#   sector_area = angel/360*math.pi*radius**2
#   return float(f"{sector_area:.2f}")
#   print(f"{sector_area:.2f}")
# sector_list=[]
# for a,b in zip(range(0,360,60),range(2,14,2)):
#   sector_area=calculator(a,b)
#   print(a,b)
#   sector_list.append(sector_area)
# print(sector_list)

# def calculate_BMI(height, weight):
#   BMI = weight / (height * height)
#   if BMI <= 16.5:
#     category="偏瘦"
#   elif 16.5<BMI <=18.5:
#       category="正常"
#   elif 18.5<BMI <=25:
#        category="偏胖"
#   elif 25<=BMI:
#         category="肥胖"
#   print(f"您的BMI分类为：{category}")
#   return float(f"{BMI:.2f}")
# a=float(input("请输入您的身高（m）："))
# b=float(input("请输入您的体重（kg）："))
# bmi=calculate_BMI(a,b)
# print(bmi)

# import statistics
# print(statistics.mean([1,2,3,4,5,6,7,8,9,10]))
# print(statistics.median([1,2,3,4,5,6,7,8,9,10]))
# #或者用 from .....import .....
# from statistics import median,mean
# print(median([1,2,3,4,5,6,7,8,9,10]))
# print(mean([3,4,5,6,7,8,9,10]))

#面向对象
# class ATM:
#     def __init__(self, 编号,银行,支行):
#         self.num=编号
#         self.bank=银行
#         self.zbank=支行
# class 纸币:
#     def __init__(self,编号,面值,发行年份):
#         self.编号=编号
#         self.面值=面值
#         self.发行年份=发行年份
# atm1=ATM("001","招商银行","南园北")
# atm2=ATM("002","中国银行","北苑")
# 纸币1=纸币("AA000000",50,"2011")
# 纸币2=纸币("AB00011",100,"2001")
# def 存钱(ATM对象,纸币对象,张数):
#   #  总金额=纸币对象.面值*张数
#     print(f"在{ATM对象.num}中，存入"+str(纸币对象.面值*张数)+"元")
# 存钱(atm1,纸币1,4)

# class 人:
#     def 放(self,放进什么里,放入什么):
#         self.item=放入什么
#         self.containts=放进什么里
#         print(f"把{self.item}放入{self.containts}")
#     def 开机(self,机器):
#         self.machine=机器
#         self.machine.启动()
# class 洗衣机:
#     def __init__(self,名称):
#         self.名称=名称
#     def 启动(self):
#         print(f"洗衣机{self.名称}正在启动")
#     def 清洗(self,需要清洗的物品):
#         self.subject=需要清洗的物品
#         print(f"清洗{self.subject}")
#     def 烘干(self,需要烘干的物品):
#         self.hg=需要烘干的物品
#         print(f"清洗{self.hg}")
# 我=人()
# 洗衣机AQ=洗衣机("AQ")
# 我.放("洗衣机AQ","衬衫")
# 我.开机(洗衣机AQ)
# #注意这里不要用我.开机(”洗衣机AQ“)。这样传入的是一个字符串 "洗衣机AQ"，而不是 洗衣机 对象洗衣机AQ。
# #因此，self.machine 被赋值为字符串 "洗衣机AQ"，而不是洗衣机对象。当尝试调用 self.machine.启动() 时，就会报错。
# 洗衣机AQ.清洗("衬衫")
# 洗衣机AQ.烘干("衬衫")

#子类父类
# class 学生:
#     def __init__(self,班级,姓名):
#         self.clsr=班级
#         self.name=姓名
#     def 去学校(self,学校):
#         self.school=学校
#         print(f"{self.clsr}{self.name}正在前往{self.school}")
# class 小学生(学生):
#     def 作业(self,作业):
#         self.homework=作业
#         print(f"小学生{self.name}正在写{self.homework}")
# class 大学生(学生):
#     def 作业(self,作业):
#         self.homework=作业
#         print(f"大学生{self.name}正在苦思冥想写{self.homework}")
# 小李=小学生("三年级17班","小李")
# 小李.作业("数学作业")
# William=大学生("大三","William")
# William.作业("工程流体力学")
# 小李.去学校("云市实验小学")

# class Cutecat:
#     def __init__(self,name,color,age):
#         self.color = color
#         self.age = age
#         self.name = name
#         print(f"{self.name}是一只{self.age}岁大的{self.color}小猫咪")
#     def 抓老鼠(self):
#         print(f"小猫{self.name}抓到了一只小老鼠")
#     def 猫叫(self):
#         print("喵"*self.age)
# cat1=Cutecat("小橘","橘色",3)
# cat1.抓老鼠()
# cat1.猫叫()

# class 学生:
#     def __init__(self, name,id,chinese,english,math):
#         self.name = name
#         self.id = id
#         self.chinese=chinese
#         self.english=english
#         self.math=math
#         self.grades={"语文":0,"数学":0,"英语":0}
#     def mean(self):
#         mean_value=(self.math+self.english+self.chinese)/3
#         print(mean_value)
#     def grade(self):
#         print(f"{self.name}的语文成绩为{self.chinese}，英语成绩为{self.english}，数学成绩为{self.math}")
#     def edit(self,chinese,english,math):
#         self.chinese=chinese
#         self.english=english
#         self.math=math
#     def self_grade (self,course,grade):
#       if course in self.grades:
#           self.grades[course]=grade
#           print(self.grades)
# 李敏=学生("李敏",1201200,78,99,97)
# 李敏.grade()
# 李敏.self_grade("语文",89)

#
# class mammal:
#     def __init__(self, name,sex):
#         self.name = name
#         self.sex=sex
#         self.eyes=2
#     def breath(self):
#         print(f"{self.name} is breathing")
#     def walk(self):
#         print(f"{self.name} is walking")
# class human(mammal):
#     def read(self):
#         print(f"{self.name} is reading")
# class cat(mammal):
#     def __init__(self,name,sex):
#         super().__init__(name,sex)
#         self.hastail = True
#     def scratch(self):
#         print(f"{self.name} is scratching")
# 猫咪1=cat("小橘","母")

# class clerk:
#     def __init__(self,name,id):
#         self.name = name
#         self.id = id
#     def printname(self):
#         print(f"员工名字为{self.name}，员工id为{self.id}")
# class fulltime(clerk):
#     def __init__(self,name,id,salary):
#         super().__init__(name,id)
#         self.salary = salary
#     def calculatesalary(self):
#         print(self.salary)
# class parttime(clerk):
#     def __init__(self,name,id,salary,workdays):
#         super().__init__(name,id)
#         self.salary = salary
#         self.workdays = workdays
#     def calculatesalary(self):
#         print(f"{self.name}的工资为{self.salary*self.workdays}")
# 张三=parttime("张三",1241,148,15)
# 张三.calculatesalary()

