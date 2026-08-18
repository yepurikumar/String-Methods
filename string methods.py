Python 3.14.4 (tags/v3.14.4:23116f9, Apr  7 2026, 14:10:54) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> #string methods
>>> #len()
>>> a='hello'
>>> len(a)
5
>>> b="singam'
SyntaxError: unterminated string literal (detected at line 1)
>>> b='singam'
>>> len(b)
6
>>> c='singam1 singam2 singam3'
>>> len(c)
23
>>> #count
>>> a='twinkle twinkle little star'
>>> count(a)
Traceback (most recent call last):
  File "<pyshell#11>", line 1, in <module>
    count(a)
NameError: name 'count' is not defined. Did you mean: 'round'?
>>> a.count('twinkle')
2
>>> a.count('t')
5
a.count('l')
4
a.count(' ')
3
len(a)
27
#find a string
a='python'
a[2]
't'
a.find('t')
2
a.find('y')
1
a.find('n')
5
b='hello'
b.find('l')
2
b.find('H')
-1
b.find('E')
-1
b[2:4]
'll'
#escape sequences
#\n->new line
#\t->tab space
a='name\nmobileno\tmailid\ncity'
print(a)
name
mobileno	mailid
city
b="name:singam\nmobileno:9848929032\tmailid:singam@narasimham.com\ncity:kakinada'
SyntaxError: unterminated string literal (detected at line 1)
b='name:singam\nmobileno:9848929032\tmailid:singam@narasimham.com\ncity:kakinada'
print(b)
name:singam
mobileno:9848929032	mailid:singam@narasimham.com
city:kakinada
#replace
a='singam3 is loading'
a.replace('singam3,singam4')
Traceback (most recent call last):
  File "<pyshell#38>", line 1, in <module>
    a.replace('singam3,singam4')
TypeError: replace() takes at least 2 positional arguments (1 given)
a.replace('singam3','singam4')
'singam4 is loading'
b='wait wait until succeed'
b.replac('wait','work')
Traceback (most recent call last):
  File "<pyshell#41>", line 1, in <module>
    b.replac('wait','work')
AttributeError: 'str' object has no attribute 'replac'. Did you mean: 'replace'?
b.replace('wait','work')
'work work until succeed'
b.replace('wait','work',1)
'work wait until succeed'
 #upper()
a='singam'
a.upper()
'SINGAM'
#lower
b='hi'
b='HI'
b.lower()
'hi'
#capitalize
c='singam'
c.capitalize()
'Singam'
c.title()
'Singam'
c[0].upper()
'S'
#title()
d='dani'
d.title()
'Dani'
e='danny'
e.title()
'Danny'
#condition
a="data"
a.isupper()
False
a.islower()
True
a.isdigit()
False
a.isalpha()
True
b='data science'
b.isalpha()
False
c='data science 123'
c.isalnum()
False

c='datascience'
c.isalnum()
True
a='singam 4'
a,startswith('s')
Traceback (most recent call last):
  File "<pyshell#74>", line 1, in <module>
    a,startswith('s')
NameError: name 'startswith' is not defined
a.startswith('s')
True
a.endswith('4')
True
#concatention
a='singam'
b='4'
print(a+b)
singam4
c='nara'
d='simham'
print(c+d)
narasimham
fname='singam'
lname='narasimham'
print(fname+lname)
singamnarasimham
print(fname+' '+lname)
singam narasimham
print((fname+' '+lname).title())
Singam Narasimham
#strip()
#lstrip(),rstrip()
a="   singam 4     '
SyntaxError: unterminated string literal (detected at line 1)
a="   singam 4     "
a.strip()
'singam 4'
a.lstrip()
'singam 4     '
a.rstrip()
'   singam 4'
#split
a='singam singam2 singam3'
a.split()
['singam', 'singam2', 'singam3']
b='kumar karthik balu ricky sai nitish'
b.split()
['kumar', 'karthik', 'balu', 'ricky', 'sai', 'nitish']
#join
a='singam singam2 singam3'
''.join(a)
'singam singam2 singam3'
' '.join(a)
's i n g a m   s i n g a m 2   s i n g a m 3'
a='singam','singam2'
''.join(a)
'singamsingam2'
' '.join(a)
'singam singam2'
#formatting
a=4
b=7
print(a+b)
11
print("the sum is',a+b)
      
SyntaxError: unterminated string literal (detected at line 1)
print('the sum is',a+b)
      
the sum is 11
b='singam'
      
print('police is',b)
      
police is singam
#format method
      
a='motlu'
      
b='pathlu'
      
print('hello {}{}'.format(a,b))
      
hello motlupathlu
print('hello {} {}'.format(a,b))
      
hello motlu pathlu
print('hello {} hello {}'.format(a,b))
      
hello motlu hello pathlu
print('hello {}\nhello {}'.format(a,b))
      
hello motlu
hello pathlu
#fstring
      
a='singam'
      
b='narasimham'
      
print(f'hello {a}{b}')
      
hello singamnarasimham
print(f'hello {a} {b}')
      
hello singam narasimham
print(f'hello {a} hello {b})
      
SyntaxError: unterminated f-string literal (detected at line 1)
print(f'hello {a} hello {b}')
      
hello singam hello narasimham
