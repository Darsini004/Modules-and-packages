#Pre-Defined
#1.Math Module
'''
import math
print(math.pi)
print(math.ceil(5.6))
print(math.floor(5.6))
print(math.factorial(6))
print(math.sqrt(25))
'''
#2.Time Module
'''
import time as t
print("hello")
t.sleep(10)
print("Hello Everyone i'm back")
'''
#3.Calendar Module
'''
import calendar as c
print(c.calendar(2035))
print(c.month(2004,9))
print(c.isleap(2004))
'''
#4.pywhatkit Module
'''
import pywhatkit as py
py.search("Dog")
'''
'''
import pywhatkit as py
py.sendwhatmsg_instantly(phone_no="+919025435486",message="Hello Ma")
'''
#5.Webbrowser Module
'''
import webbrowser as wb
wb.open_new_tab("https://www.google.com/search?q=Dog")
'''
#6.Socket Module
'''
import socket as s
name=s.gethostname()
print(name)
'''
#7.Decimal Module
'''
import decimal as d
print(d.Decimal(3.7))
print(d.Decimal(7.9))
b=d.Decimal(6.8)
c=d.Decimal(8.34)
print(b.max(c))
print(b.min(c))
print(b.copy_abs())
print(b.copy_negate())
print(b.copy_sign(c))
'''
#8.System module
'''
import sys as s
print(s.version)
a=dir(s)
print(a)
'''
'''
import sys as s
s.stdout.write("Hello")
age=17
if age<18:
    s.exit("eligible")
else:
    print("Not eligible")
'''
#9.Random MOdule
'''
import random as r
print(r.random())
print(r.randint(1,10))
print(r.randrange(1,20,5))
'''
#Generating otp
'''
import random as r
otp=""
for i in range(4):
    otp+=str(r.randint(1,9))
print(otp)
'''
#10.queue module
'''
import queue as q
s=dir(q)
print(s)
'''
import queue as q
a=q.Queue(maxsize=5)
a.put(1)
a.put(2)
a.put(3)
a.put(4)
a.put(5)
print(a.get())
print(a.get())
print(a.get())
print(a.get())
print(a.get())
