# print("Hello Swapnil!")
# # use the "in" operator
# barcelona_fc_roster = ['Alvis', 'Messi', 'Fabregas']
# name = input('Enter name to check: ')
# if name in barcelona_fc_roster:
#     print('found',name, 'on the roaster.')
# else:
#     print('could not find',name,'on the roaster.')

# barcelona_fc_roster = ['Alvis', 'Messi', 'Fabregas']
# name=input('Enter name to check: ')
# if name not in barcelona_fc_roster:
#     print('could not found',name, 'on the roaster.')
# else:
#     print('found',name,'on the roaster.')

# my_dict = {'A'':1, 'B':2, 'C':3}
#           if'B' in my dict:
#           print("'B' found")
# # Member operator does not check valuees
# if 3 in my_dict:
# print('Found3')
# else:
# print('3 not found')

# w=500
# x=500+500
# y=w+w
# z=x
# if z is x:
#     print('z and x are bound to the same object')
#     if z is not y:
#         print ('z and y are not bound to the same object')

# string_text=("csvcjhsvdcjsdskjdbskcjdjcbskcnskcjnckjscbsducscknscjsncjkscbsjcsc shdcsjdchsbkc")
# print(string_text)

# my_num_list = [1,2,3
#                ,4,5,6
#                ,7,8,9,]
# print(my_num_list)

# Conditional statement
# num = int(input("Enter the number"))
# num_to_check = "positive" if num>0 else "negative"
# print(num_to_check)

# num=int(input("Enter the number: "))
# i=1
# while i<=num:
#     print(i)
#     i=i+1

# decending 
# i=10
# while i>=1:
#     print(i, end=' ')
#     i=i-1   

# num=5
# i=1
# fact=1
# while i<=5:
#     fact=fact*i
#     i=i+1
# print('factorial of',num,'is',fact)

# total=0
# counter=0
# user_inp=int(input())
# while user_inp>0: #get value until 0(or less)
#     total =total+user_inp
#     counter=counter+1
#     user_inp=int(input())
# print(f'Average:{total/counter:.0f}\n')

# user_num=int(input())
# counter=1
# while counter<=10:
#     print(f'{user_num} * {counter} = {user_num*counter}')
#     counter +=1

# user_num =int(input()) # for random multiple
# counter = 1
# end_value =int(input())
# while counter<= end_value:
#     print(f'{user_num}*{counter} = {user_num*counter}')
#     counter+=1

# m=5
# print(m*5)

# wages = 20
# hours = 35
# week =52
# salary=wages*hours*week
# print(salary)

# print('1\n2\n3\n4')

# for c in 'python': # break statement
#     if c=='t':
#         break
#     print(c)

# for c in 'python': # continue statement
#     if c=='t':
#         continue
#     print(c)

# names = ['jayesh','chetan','manish','varsha','jai']
# num = int(input('enter number of names to print:'))
# for i in range(len(names)):
#     if i==num:
#         break
#     print(names[i],end=' ')
# else:
#     print("all names printed.")

# origin =[4,8,10] #enumerate key use 
# for index, value in enumerate(origin):
#     print(f'element {index} : {value}' )

# def print_summary(oid,items,price):
#     print("oid",oid)
#     print("items",items)
#     print("price",price)
# summary= print_summary(42,5,41.5)

# def print_menu(): # print function
#     print("Today's Menu:")
#     print('1)Ice cream')
#     print('2)Ginger rasam')
#     print('3)quit\n')
# quiet_program =False
# while not quiet_program:
#     print_menu()
#     choice =int(input('enter choice:'))
#     if choice ==3:
#         print('goodbye')
#         quiet_program =True
#     else:
#         print('order :',end='')
#         if choice== 1:
#             print('ice cream')
#         elif choice == 2:
#             print('Ginger rasam')
#             print()

# def add(x,y): #polymorphisam (dyanmic)
#     return x+y
# a=add(1,4)
# print (a)
# n= add("tora","bora")
# print (n)

# print('No_parking',end=' ')
# print('2:00-6:00 am')

# user_name = input()
# print(user_name, end=' ')
# print ('Hello and welcome to CS online')

# print('first name:',end=' ')
# first_name= input()
# print(first_name)
# print('location:',end=' ')
# location_name =input()
# print(location_name)
# print('whole number:',end=' ')
# whole_number=input()
# print(whole_number)
# print('plural noun',end=' ')
# plural_noun=input()
# print(plural_noun)

# bob_salary= 25000
# tom_salary= 30000
# bob_salary=tom_salary
# tom_salary=tom_salary*1.2
# total_salary=bob_salary+tom_salary

# miles= float(input('Enter the distance in miles'))
# hour_to_fly = miles/500.0
# hours_to_drive =miles/60.0
# print(miles,'miles would take:')
# print(hour_to_fly,'hours to fly')
# print(hours_to_drive,'hours to drive')

# user_val=927
# one_digit =user_val % 10
# # tmp_value=user_val//10
# print(one_digit)

# def cal_circle_area(circle_diameter): # redundant code
#     pi_val =3.14
#     circle_radius = circle_diameter/2.0
#     circle_area =pi_val*circle_radius*circle_radius
#     return circle_area
# # pizza_diameter_1 = 12.0
# # pizza_diameter_2 =14.0
# total_pizza_area =cal_circle_area(12)+cal_circle_area(14)
# print('A12 and 14 inch pizza has',end=' ')
# print(f'{total_pizza_area:.2f}',end=' ')
# print('square inches combined.')

# #unit convert
# cm_per_inch =2.54
# inches_per_foot =12
# def height_us_to_cm(feet,inches):
#     total_inches =feet*inches_per_foot+ inches
#     cm =total_inches*cm_per_inch
#     return cm
# i_feet =6
# i_inches =4

# centimeters =height_us_to_cm(i_feet,i_inches)
# print('centimeters:',centimeters)

# FOR SQUARE 
# def compute_sqr(num_sqr):
#     return num_sqr*num_sqr
# add_sqr=compute_sqr(5)+compute_sqr(5)+compute_sqr(5)
# print(add_sqr)

#Import Math (use formula from software)
# import math
# def cal_area(rad):
#     area = math.pi*rad*rad
#     return area
# area1=cal_area(5)
# # print(area1)
# print(f'{area1:.2f}sq.cm')

# def calc_ebay_fee(sell_price):
#     p50=0.13 #for amount$50 and lower
#     p50_to_1000 =0.05 #for $50.01-$1000
#     p1000 =0.02 #for $1000 and higher
#     fee = 0.50 # fee to list item
#     if sell_price<= 50:
#         fee = fee+(sell_price*p50)
#     elif sell_price<= 1000:
#         fee=fee +(50*p50)+((sell_price-50)*p50_to_1000)
#     else:
#         fee=fee+(50*p50)+((1000-50)*p50_to_1000)+((sell_price-1000)*p1000)
#     return fee
# selling_price= float(input())
# print('ebay fee $',cal_ebay_fee(selling_price))

# ***convert global vairable to local variable***
# employee_name= 'N/A'
# def get_name():
#     global employee_name
#     name =input('Enter the employee name ')
#     employee_name =name
# get_name()
# print('employee name:',employee_name)

# print(globals())

#***** TYPES OF ARGUMENTS*****

#positional funsction

# def info(name,address):
#     print(f'Hello i m {name}, i m from {address}')
# my_info =info("swapnil","nagpur")
# print(my_info)

# ***Keyword****
# def info(name,address):
#     print(f'Hello i m {name}, i m from {address}')
#     my_info = info(address="Nagpur",name="swapnil")
#     print(my_info)

#****default***
# def info(name="swapnil", address="nagpur"):
#     print(f'Hello i m {name}, i m from {address}')
# my_info = info("aakash")
# print(my_info)

# ***variable length argument****
# def addition(*nums):
#     print(nums)
#     sum =0
#     for num in nums:
#         sum+=num
#     return sum
# print(addition(2,3))
# print(addition(2,3,5))
# print(addition(2,3,5,7,8))
# print(addition(3,5,6,8,2,3,5,8,9))

#*****keyword length****
# def addition(**nums):
#     return sum(nums.values())
# print(addition(num1=2,num2=5))
# print(addition(num1=2,num2=4,num3=5))
# print(addition(num1=2,num2=4,num5=8))

#*****Advanced string (slicing)*****
# my_str ="Bhavesh"
# print(my_str[5])
# print(my_str[0:6])
# print(my_str[0:-4])

# my_str ="jayesh patel"
# print(my_str[0:7])

# string_var ="hey folks"
# print(string_var[:5])
# print(string_var[5:])
# print(string_var[1:5])
# print(string_var[:])

#*****string stride****
# my_str ='The fox jumoed the brown llama'
# print(my_str[0:10:2])

# numbers='0123456789'
# print(f'all numbers:{numbers[::]}')
# print(f'every even number:{numbers[::2]}')
# print(f' every third number 1 and 8:{numbers[1:9:3]}')

# #Field width
# print(f'{"player Name":16}{"Goals":8}')
# print("-"*24)
# print(f'{"sadio mane":16}{"22":8}')
# print(f'{"Gabrial jeses":16}{"7":8}')


# print(f'{"player Name":>16}{"Goals":>8}')
# print("-"*24)
# print(f'{"sadio mane":>6}{"22":>8}')
# print(f'{"Garial jess":>6}{"7":>8}')

#*****Replace method****
# phrase ="the fox jumped overr the brown llama"
# phrase=phrase.replace('fox','wolf')
# print(phrase)

# find method
# my_str ='Boo Hoo!'
# print(my_str.find('!'))
# print (my_str.find('oo',2))
# print(my_str.find('oo',2,4))
# print(my_str.rfind('oo')) #reverse
# print(my_str.count('oo'))

# txt='python academy'
# print(txt.capitalize())

# x= txt.lower()
# # print(x)

# x=txt.upper()
# print(x)

# x=txt.strip() # help to remove extra space
# print(x)

# x=txt.title()
# print(x)

#splitting a string into token
# string ='music/artist/songs.mp3'
# my_token=string.split('/')
# print(my_token)

# web_path =['I', 'love', 'pythion']
# seprator ='/'
# url =seprator.join(web_path)
# print(url)

# advanced lists

# my_list =list['123']
# print(my_list)

# user_input =input()
# token = user_input.split() # split into seprate strings
# print('token are:',token)

#convert strings to intergers
# num =[]
# for token in token:
#     nums.append(int(token))
# print (num)


#nested list

# nested_list = [ [1,2], # always sequence firstly row and then column

# modify a list during iteration :-
# my_list =[3.2,5.0,16.5,12.25]
# for i in range(len(my_list)):
#     my_list[i]+=10
# print(my_list)

# x=4
# w=2
# y=3*(x+10/w)
# print(y)

# List comprehension  (i = iterable variable)
# my_list =[10,20,30]
# list_plus_5 =[(i+5) for i in my_list]
# print('new list contains:', list_plus_5)

# conditional list comprehension

# numbers= [int(i) for i in input('enter numbers:').split()]

# return a list of only even numbers
# even_numbers =[i for i in numbers if(i% 2)==0]
# print('even numbers only:', even_numbers)



# numbers = [int(i) for i in input('enter numbers: ').split()]
# sorted_numbers = sorted(numbers)
# print('\nOriginal numbers:',numbers)

# USING THE KEY ARGUMENT

# names = ['Ram','shyam','Krishna','laxman']
# print(names)
# no_key_sort = sorted(names)
# print ('sorting without key:', no_key_sort)
# key_sort = sorted(names,key=str.lower)
# print('sorting with key:',key_sort)

# my_list = [[25]],[[15,25,35],[10,15]]
# sorted_list =sorted(my_list,key=max)
# print(sorted_list)

# dict update
# my_dict={'apple':10,'banana':3, 'orange':7,'mango':8}
# print(my_dict)
# my_dict.update(apple=15,mango=20)
# print(my_dict)
# del my_dict['banana'] # for delete any element
# print(my_dict)
# if'papaya' in my_dict:
#     print("key exists in the dictionary.")
# else:
#     print("key does not in the dictionary.")

# # itterating over a dictionary
# num_calories=dict(coke=90,coke_zero =0, pepsi=94)
# for soda,calories in num_calories.items():
#     print(f'{soda}:{calories}')
# for soda in num_calories.keys(): # for keys()
#     print(soda)

# for key,value in enumerate(num_calories): # for enumerate (find index and values)
#     print(key,'-->',value)

# dictionary nesting:

# students = {}
# print(type(students))
# students{'Aman'} ={'Grade'A+','studentid': 22321}
# print(students)

# # creating a nested dictionary
# students_records = {"jay" :{"age":20,"grade":"A","subjects":["Math","Science","English"]},
#                     "Ajay":{"age":19,"grade":"B","subjects":["History","Geography","Physics"]},
#                     "Bob":{"age":21,"grade":"A","subjects":["Computer science","Math","Chemistry"]}
# }
# print(students_records)
# for k,v in students_records.items():
#     print(f'{k}:{v}')
# print(students_records['jay']['age'])

#OOPs
# class person:
#     def say_hi(self):
#         print("Hi how are you?")
# p= person ()
# p.say_hi()
# person().say_hi()

# class person:
#     def __init__(self,fname,lname):
#         self.fname= fname
#         self.lname= lname
#     def say_hi(self):
#         print(f'Hello iam{self.fname} {self.lname}')
        
# a=person("swapnil","Bhagwat")
# a.say_hi()
# b=person("saie","gulkari")
# b.say_hi()

# class Time:
#     def __init__(self):
#         self.hours=0
#         self.minutes=0
# my_time =Time()
# print(f'{my_time.hours} hours',end=' ')
# print(f'and{my_time.minutes} minutes')

# my_time.hours =7
# my_time.minutes = 15
# print(f'{my_time.hours} hours',end=' ')
# print(f'and{my_time.minutes} minutes')

#instance method

# class Time:
#     def __init__(self):
#         self.hours=0
#         self.minutes=0
#     def print_time(self):
#         print('Hours:',self.hours,end=" ")
#         print('Minutes:',self.minutes)
# time1 =Time()
# time1.hours =7
# time1.minutes =15
# time1.print_time()

# class Employee:
#     def __init__(self):
#         self.wage =0
#         self.hours_worked =0
#     def calculation_pay(self):
#         return self.wage*self.hours_worked
# alice =Employee()
# alice.wage =9.25
# alice.hours_worked =35
# print(f'Alice earned{alice.calculation_pay():.2f}')

# class Employee:
#     def __init__(self,name, wages =8.25, hours=20):
#         self.name =name
#         self.wages =wages
#         self.hours =hours

# todd =Employee('Todd')
# jason =Employee('jason')
# tricia =Employee('tricia', wages =12.50, hours=40)
# employees =[todd,jason,tricia]
# for e in employees:
#     print(f'{e.name} earns {e.wages*e.hours:.2f} per week') 

# a=int(input())
# b=int(input())
# try:
#     div=a/b
#     print(div)
# except:#Zero divison error:
#         print("cannot divide by zero")
    
# except:#value error:
#     print("invalid input")
# except:#Name error:
#     print("variable not found")

# def divide(a,b):
#     z=-1
#     try:
#         z =a/b
#     except ZeroDivisionError:
#         print('cannot divide by zero')
#     finally:
#         print('Result is',z)
# divide(10,5)


# class LessThanZeroError(Exception):
#     def __init__(self,value):
#         self.value =Value
# my_num=int(input('Enter number:'))
# if my_num<0:
#     raise LessThanZeroError('my_num must be greater thand 0')
# else:
#     print('my_num:', my_num)

# def get_weight():
#     weight =int(input('Enter the weight (in pounds): '))
#     if weight<0:
#         raise ValueError('Invalid weight')
#     return weight
# def get_height():
#     height=int(input('Enter the height (in inches)'))
#     if height<0:
#         raise ValueError('Invalid height')
#     return height
# user_input =''
# while user_input !='q':
#     try:
#         weight =get_weigh()
#         height =get_height()

#         bmi=(float(weight)/float(height*heigh))*703
#         print('BMI:',bmi)
#         print('CDCC:18.6-24.9 normal)\n')
#     except:
#         print(excpt)
#         print('cound not calculate info.\n')

#     user_input =input("")

