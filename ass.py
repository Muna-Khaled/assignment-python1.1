#q1.1
#Print all integers from num1 to num2
def num(num1,num2):
    for m in range(num1,num2+1):
        print(m)
num(5,9)

#q1.2
#Print all the multiples of a number from start to stop points

def num_multip(n,start,stop):
    for m in range(start, stop+1):
        if m %n==0: #بحسب هون باقي قسمة mعلى n 
            print(m)
num_multip(3,1,15)

#q1.3
#Print integers 1 to 100. If divisible by 5, print "Divided by 5" instead.
#  If divisible by 10, print "Divided by 10" instead.

def num():
    for i in range(1,100):
        if i %10==0:
            print("devide by 10")
        elif i %5==0:
            print("divided by 5")

        else:
            print(i)
num()

#q1.4
#Add odd integers from 0 to 500,000, and print the final sum.

def sum_odd_num():
    totalSum=0
    for m in range(1,500000):
        if m %2==0:
            totalSum+=m
    print(totalSum)

sum_odd_num()

#q1.5
#Print positive numbers starting at 2018, counting down by fours.
def c():
    for m in range(2018,0,-4):
        print(m)
c()

#q1.6
#Set three variables: lowNum, highNum, mult.
#  Starting at lowNum and going through highNum,
#  print only the integers that are a multiple of mult.
#  For example, if lowNum=2, highNum=9, and mult=3,
#  the loop should print 3, 6, 9
# هون بدو يطبعلي كل الاعداد الي بين رقمين 

def num(lownum , highnum , multiple):
    for m in range(lownum , highnum+1):
        if m %multiple==0:
            print(m)
num(2,9,3)


#q1.7
#Create a function that will receive a list with two numbers.
# Print the first value and return the second.
def num(lst):
    print(lst[0])
    return lst[1]
result =num([10,20])
print("print retern the sec num ",result)

#q1.8
#Create a function that accepts a list and returns the sum of the first value in the list plus 
# the list's length. Example: first_plus_length([1,2,3,4,5])
#  should return 6 (first value: 1 + length: 5)

def first_lenght(lst):
    return lst[0] + len(lst)
result=first_lenght([1,2,3,4,5])
print("the result is :", result)

#q1.9
#Write a function that accepts a list and creates a new list containing only 
# the values from the original list that are greater than its 2nd value. 
# Print how many values this is and then return the new list. If the list has less than 2 elements,
#  have the function return False. Example: values_greater_than_second([5,2,3,2,1,4])
#  should print 3 and return [5,3,4]
#Example: values_greater_than_second([3]) should return False

def val(lst):
    if len(lst)<2:
       return False
    second_val = lst[1]
    newlist =[]

    for valu in lst:
        if valu > second_val:
         newlist .append(valu)   

    print(len(newlist))
    return newlist
result =val([5,2,3,2,1,4])
print("the new list is :", result)

#q1.10
#Example: values_greater_than_second([3]) should return False
#Write a function that accepts two integers as parameters: size and value. 
#The function should create and return a list whose length is equal to the given size,
#and whose values are all the given value.
#Example: length_and_value(4,7) should return [7,7,7,7]
#Example: length_and_value(6,2) should return [2,2,2,2,2,2]

def lenght_val( size , value):
    newlist = [value]*size 
    return newlist
result =lenght_val(4,7)
print("like example one :",result)

resultt =lenght_val(6,2)
print("like example two :",resultt)


#q1.11
#Given a list, write a function that changes all positive numbers in the list to "big".
#Example: biggie_size([-1, 3, 5, -5]) returns that same list, but whose values are
#now [-1, "big", "big", -5]

def size(lst):
    for m in range(len(lst)):
        if lst[m]>0:
            lst[m] =" big"
    return lst
result = size([-1,3,5,-5])
print("the result is :", result)

#q1.12
#Given a list of numbers, create a function to replace the last value with the number of positive values.
#(Note that zero is not considered to be a positive number).
#Example: count_positives([-1,1,1,1]) changes the original list to [-1,1,1,3] and returns it
#Example: count_positives([1,6,-4,-2,-7,-2]) changes the list to [1,6,-4,-2,-7,2] and returns it

def pos_num(lst):
    count =0
    for n in lst:
        if n >0:
            count +=1
    if len(lst)>0:
        lst[-1]=count
    return lst
result =pos_num([-1,1,1,1])
print (" the  result of example one is :",result)

resultt =pos_num([1,6,-4,-2,-7,-2])
print (" the  result of example two is :",resultt)

#q1.13
#Create a function that takes a list and returns the average of all the values.x
#Example: average([1,2,3,4]) should return 2.5

def ava_num(lst):
    if len(lst)==0:
        return None
    tot_num = sum(lst)
    average = tot_num / len(lst)
    return average
result = ava_num([1,2,3,4])
print(" the average number is :" ,result)

#q1.14
#Create a function that takes a list and returns a dictionary that has the sumTotal, average, 
# minimum, maximum and length of the list.
#Example: ultimate_analysis([37,2,1,-9]) should
#return {'sumTotal': 31, 'average': 7.75, 'minimum': -9, 'maximum': 37, 'length': 4 }

def num(lst):
    if len(lst)==0:
        return None
    num_analysis={
        'sumTotal':sum(lst), 'average':sum(lst)/len(lst),
        'min': min(lst),'max': max(lst),
       ' lenght': len(lst)
       }
    return num_analysis
result = num([37,2,1,-9])
print("the list is :" ,result)

#q1.15
#Create a function that takes a list and return that list with values reversed. 
# Do this without creating a second list. Example: reverse_list([37,2,1,-9]) should return [-9,1,2,37]

def res_list(lst):
    lst.reverse()
    return lst
result = res_list([37,2,1,-9])
print ("rev the list is :" , result)

