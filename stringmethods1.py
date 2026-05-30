Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> #string methods
>>> a="codegnan"
>>> len(a)
8
>>> b="pavani manda"
>>> len(b)
12
>>> c=""
>>> len(c)
0
>>> d="  "
>>> len(d)
2
>>> a="twinkle twinkle little star"
>>> a.count("twinkle")
2
>>> a.count("t")
5
>>> a.count(" ")
3
>>> #find a string
>>> a="python"
>>> a.find("h")
3
>>> a.find("p")
0
>>> b="hello"
>>> b.find("l")
2
>>> a.find("c")
-1
>>> a="pppppp"
>>> a.find("p")
0
>>> f="ssssss"
>>> f.find("s")
0
>>> #escape sequences
>>> #\n ->new line
>>> #\t ->tab space
>>> a="name\nmailid\tmobileno"
>>> print(a)
name
mailid	mobileno
>>> b="name:pavani\nmailid:pavani@manda.com\nmobileno:12345678"
print(b)
name:pavani
mailid:pavani@manda.com
mobileno:12345678
#replace
a="wait until you suceed"
a.replace("wait","work")
'work until you suceed'
b="dhoni  has finished his cricket in ipl"
b.replace("finished","completed")
'dhoni  has completed his cricket in ipl'
a="wait wait until you succeed"
a.replace("wait","work")
'work work until you succeed'
a.replace("wait","work",1)
'work wait until you succeed'
#uppercase
a="pavani"
a.upper()
'PAVANI'
b="CODEGNAN"
b.lower()
'codegnan'
c="greeshma"
a.upper("g")
Traceback (most recent call last):
  File "<pyshell#45>", line 1, in <module>
    a.upper("g")
TypeError: str.upper() takes no arguments (1 given)
c.capitalize()
'Greeshma'
d="tilak varma"
d.title()
'Tilak Varma'
a="welcome"
a.isupper()
False
a.islower()
True
b="welcome to python course"
b.isalpha()
False
c="welcometopythoncourse"
c.isalpha()
True
d=1234
d.isdigit()
Traceback (most recent call last):
  File "<pyshell#57>", line 1, in <module>
    d.isdigit()
AttributeError: 'int' object has no attribute 'isdigit'
e="123456789"
e.isdigit()
True
a.isdigit()
False
#alnum
#aphpabets,numericals
a="pavani0502"
a.isalnum()
True
b="munni@23"
b.isalnum()
False
c="cloudcomputing"
c.startswith("c")
True
c.endswith("g")
True
c.startswith("r")
False
c.endwith("t"0
          
SyntaxError: '(' was never closed
c.endswith("t")
          
False
#strip
          
#lstrip(),rstrip()
          
x="     pavani    "
          
x.strip()
          
'pavani'
x.lstrip()
          
'pavani    '
x.rstrip()
          
'     pavani'
#split()
          
a="python java c c++"
          
a.split()
          
['python', 'java', 'c', 'c++']
b="pythonjava"
          
b.split()
          
['pythonjava']
c=" i am a good player"
          
c.split()
          
['i', 'am', 'a', 'good', 'player']
