"""print("muskan\n"*3)
print("\\tcurrent\\new\\folder")
print(r"\tcurrent\new\folder")

#program to find odd or even with function

def check_even_odd(num):
    if num % 2 == 0:
        print(num, "is Even")
    else:
        print(num, "is Odd")

number = int(input("Enter a number: "))
check_even_odd(number)"""

'''dict={"name":"muskan","age":20,"city":"vijayawada"}
dict.update({"name":"raj"})
print(dict)
print(dict.get("name"))
print(dict.keys())'''

'''def count(*args):
    print(type(args))
count(1,2,3,4,5)'''

'''def dicts(**kwargs):
    print(type(kwargs))
count(name="muskan",age=20,city="vijayawada")'''

#4 pillars of oops
#encapsulation
#abstraction
#inheritance
#polymorphism

'''x="sriram"
x=x[1:-1]
print(x[::-1])'''

'''while True:
    print("hi")'''
    
#take a number as input and find the sum of numbers from 1 to that number
'''n=int(input())
sum=0
for i in range(1,n+1):
    sum+=i
    print(sum)'''
    
n = int(input())
sum = 0
while n > 0:
    sum = sum + n
    n = n - 1
print(sum)

