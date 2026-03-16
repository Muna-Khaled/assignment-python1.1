# this one for the qustion two in assignment one 
# q2.
x = [ [5,2,3] , [10,8,9]]
students = [
    {'first_name ': 'michael', 'last_name':'jorden' },
    {'first_name ': 'john', 'last_name':'rosales'}
]
sports_directory = {
    'basketball' : ['kobe','jordan' , 'james', 'curry'],
    'soccer' : ['messi' , 'ronaldo ','rooney']
}
z=[ { 'x' : 10 , 'y':20}] 
x[1][0] = 15
students[0]['last_name']='bryant'
sports_directory['soccer'][0] = 'andres'
z[0]['y']=30
print("x:", x)
print("students:", students)
print("sports_directory:", sports_directory)
print("z:", z)



# qustion three in assignment one 

def iterateDictionary(list):
    for i in list:
        output=[]
        for n, value in i.items():
            output.append(f"{n}-{value}")# f-string لدمج المتغيرات بسهولة
        print(",".join(output))

students = [ 
    {'first_name ': 'michael', 'last_name':'jorden'},
    {'first_name ': 'john', 'last_name':'rosales'},
    {'first_name ': 'mark', 'last_name':'guillen'},
    {'first_name ': 'kb', 'last_name':'tolen'}
]
iterateDictionary(students)


# qustion  four in assignment one 
# the output:


#q4.1
def a():
	return 5
print(a())
 # 5

#q4.2
def a():
	return 5
print(a()+a())
#10 لانو 5+5=10


#q4.3
def a():
	return 5
	return 10
print(a())
# الناتج 5 لانو ما شاف قيمة ال 10 

#q4.4
def a():
	return 5
	print(10)
print(a())
# الناتج 5  ,ما نفذ لانو البرينت جاي بعد الريتيرن 

#q4.5
def a():
	print(5)
x = a()
print(x)
# الناتج 5 و none


#q4.6
def a(b,c):
	print(b+c)
print(a(1,2) + a(2,3))
# الناتجTypeError
#  لانو فش ريتيرن لو الكود صحيح كامل برجع 3و5

#q4.7
def a(b,c):
	return str(b)+str(c)
print(a(2,5))

# 25 لانو حول الارقام لسترنج

#q4.8
"""
def a():
	b = 100
	print(b)
	if b < 10:
    	return 5
  else:
        return 10
	return 7
print(a())

#هون عنا عدة اخطاء الول اشي الريتيرن قبل البرنت ف بترك البعد الريتيرن 
# كمان في مشكلة بالسبيسات بحيث ال ايلس مش بنفس المستوى
# the output : error
"""
#q4.9
"""
def a(b,c):
	if b<c:
    	return 7
	else:
    	return 14
	return 3
print(a(2,3))
print(a(5,3))
print(a(2,3) + a(5,3))
copy
#10
def a(b,c):
	return b+c
	return 10
print(a(3,5))
copy
#11
b = 500
print(b)
def a():
	b = 300
	print(b)
print(b)
a()
print(b)
copy
#12
b = 500
print(b)
def a():
	b = 300
	print(b)
	return b
print(b)
a()
print(b)
copy
#13
b = 500
print(b)
def a():
	b = 300
	print(b)
	return b
print(b)
b=a()
print(b)
copy
#14
def a():
	print(1)
	b()
	print(2)
def b():
	print(3)
a()
copy
#15
def a():
	print(1)
	x = b()
	print(x)
	return 10
def b():
	print(3)
	return 5
y = a()
print(y)
"""
# عنا عدة اخطاء هون اول خطا المسافات ازم تكون متساويه بال if -else
#السطر الي في return 3 مش راح ينفذ  الي بعدو
# ال #10 بتساويش ال 10 
#الريتيرن 10 مش راح ينفذ