#loops
#for,while,range,break,continue,pass
#for loop
'''a=[10,20,30,40,50]
for i in a:
    print(i)'''
'''a=[10,20,30,40,50]
for i in a:
    print(i,end="")'''
'''a=[10,20,30,40,50]
for i in a:
    print(i,end=" ")'''
'''a=[10,20,30,40,50]
for i in a:
    print(i,end=",")'''
'''a=[10,20,30,40,50]
for i in a:
    print(i)
    print(type(a))
    print(type(i))'''
'''a=(4,5,6,7,8)
for i in a:
    print(i)
    print(type(i))
    print(type(a))'''

'''a={2,3,4,5,6}
for i in a:
    print(type(a))
    print(type(i))'''
'''a={"name":"naga","year":2026,"month":6}
for i in a:
    print(i)
    print(type(a))
    print(type(i))
for i in a.values():
    print(i)
    print(type(a))
    print(type(i))
for i in a.items():
    print(i)
    print(type(a))
    print(type(i))'''
'''a=[4,5.5,"naga",5+6j,True,False]
for i in a:
    print(i)
    print(type(a))
    print(type(i))'''
'''a="codegnan"
for i in a:
    print(i)
    print(type(a))
    print(type(i))'''
'''fruits=["apple","mango","grapes"]
for i in fruits:
    print(i,end=" ")'''
'''a=["codegnan","python","course"]
#o/p ['CODEGNAN","PYTHON','COURSE']
#print(a.upper())#error
#b=str(a)
#print(b.upper())#error
b=[]
for i in a:
    b.append(i.upper())
print(b)'''
#while loop
'''a=10
while a>1:
    print(a)'''
'''a=10
while a>=1:
    print(a)
    a=a-1#a-=1'''
'''a=10
while a>1:
    a=a-1
    print(a)'''
'''a=20
while a>6:
    print(a)
    a+=1'''
'''a=6
while a<20:
    print(a)
    a+=1'''
'''a=20
while a>6:
    print(a)
    a-=1'''
#voting by using while loop
'''while True:
    age=int(input("enter the age"))
    if age>=18:
        print("eligible for vote")
    else:
        print("not eligible")#by this we get the again input value without comeback and enter the run code("while True")'''
#Marks checking by using while loop
'''while 1:
    marks=int(input("enter the marks"))
    if marks==80:
        print("eligible for the certificate")
    else:
        print("not eligible")#for while you can take "while True or while 1".'''
#range()
#the range function returns a sequence of numbers,starting from "0" by default and increments by one by one and stops before a specified number.
#start-stop-step
'''for i in range(10):
    print(i)#stop'''
'''for i in range(5,15):
    print(i)'''
'''for i in range(1,101):
    print(i,end=" ")'''
#0,3,6,9,12,15,18,21,24,27
#2,4,6,8,10,12,14,16,18
#5,10,15,20,25,30,35,40,45
'''for i in range(0,30,3):
    print(i)'''
'''for i in range(2,20,2):
    print(i)'''
'''for i in range(5,50,5):
    print(i,end=",")'''
#Student marks by using loops
'''while 1:
    a=int(input("enter marks"))
    for a in range(91,102):
        print("Grade-A")
    for a in range(81,92):
        print("Grade-B")
    for a  in range(71,82):
        print("Grade-C")
    for a in range(61,72):
        print("Grade-D")'''#error because it iterates multiple times
#Student marks by using conditions
'''while 1:
    a=int(input("enter marks"))
    if a in range(91,102):
        print("Grade-A")
    elif a in range(81,92):
        print("Grade-B")
    elif a  in range(71,82):
        print("Grade-C")
    elif a in range(61,72):
        print("Grade-D")'''
#Break, Continue, Pass(it works only forloop and while loop)
#the "Break" ststement is used to terminate the entire loop.
#the "continue" statement is skips the current iteration and rest of the code will continue.
#a "pass" ststement is a null statement it does nothing.but syntatically we need.
#Break
'''a=10
while a>1:#here the condition satisfied it goes to the iteration.and prints the values.
    print(a)
    a=a-1
    if a==7:
        break'''    #it stops before the specified number.

'''a=20
while a>5:
    a=a-1
    print(a)
    if a==10:
        break'''
'''a=20
while a>5:
    a=a-1
    if a==10:
        break
print(a)'''#here it not iterates the value
'''a=20
while a>5:
    a=a-1
    print(a)'''
'''a=20
while a>5:
    print(a)
    a=a-1
    if a==8:
        break'''
'''for i in range(20):
    if i==13:
        break
    print(i)'''
'''a="python"
for i in a:
    if i=="h":
        break
    print(i)'''
#continue
'''a=30
while a>10:
    a=a-1
    if a==19:
        continue
    print(a)'''
'''a=40
while a>15:
    a=a-1
    if a==25:
        continue
    print(a)'''

'''a=30
while a>10:
    a=a-1
    if a==19:
        continue
print(a)'''
'''for i in range(25):
    if i==17:
        continue
    print(i)'''
'''a="python"
for i in a:
    if i=="y":
        continue
    print(i)'''
#pass
'''a=15
while a>10:
    print(a)
    a=a-1
    if a==14:
        pass'''
'''for i in range(20):
    if i==15:
        
    print(i)'''#error
'''for i in range(20):
    if i==14:
        pass
    print(i)'''
#by using continue and break
'''a=30
while a>5:
    a-=1
    if a==12:
        continue
    if a==10:
        break
    print(a)'''
#Student Attendence Report by using conditions and loops concepts
'''students=int(input("enter the no.of students"))
p=0
a=0
for i in range(1,students+1):
    b=input(f"student attendence {i} p or a")
    if b=="p":
        p+=1
    elif b=="a":
        a+=1
print("ATTENDENCE REPORT.................")
print("total students:",students)
print("total presenties",p)
print("total absenties",a)'''

'''a=[7,18,12,15,2,4,17]
#print even index values
for i in range(len(a)):
    if i%2==0:
        print(a[i])
#print even values
b=[i for i in a if i%2==0]
print(b)'''
