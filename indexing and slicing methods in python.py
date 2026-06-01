Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#--------------------------------------------------------------------------------Indexing in pythin-------------------------------------------------------------------------------------
a="vijayawada"
a[0]+a[1]+a[2]+a[3]+a[4]
'vijay'
a="vijayawada is a royal city"
a[0]+a[1]+a[2]+a[3]a[4]a[5]a[6]a[7]+a[9]
SyntaxError: invalid syntax
a[0]+a[1]+a[2]+a[3]+a[4]+a[5]+a[6]+a[7]+a[9]
'vijayawaa'
a{11}+a[12]
SyntaxError: invalid syntax
a[11]+a[12]
'is'
a[14]
'a'
a[16]+a[17]+a[18]+a[19]+a[20]
'royal'
a{22]+a[23]+a[24]+a[25]
SyntaxError: closing parenthesis ']' does not match opening parenthesis '{'
a[22]+a[23]+a[24]+a[25]
'city'
#negitive indexing_-------------------------------
a="I am in python class"
a[-20]
'I'
a[-18]+a[17]
'aa'
a[-18]+a[-17]
'am'
a[-15]+a[-14]
'in'
a[-12]+a[-11]+a[-10]+a[-9]+a[-8]+a[-7]
'python'
>>> a[-5]+a[-4]+a[-3]=a[-2]+a[-1]
SyntaxError: cannot assign to expression here. Maybe you meant '==' instead of '='?
>>> a[-5]+a[-4]+a[-3]+a[-2]+a[-1]
'class'
>>> #------------------------------------------------------------------------------slicing in python---------------------------------------------------------------------------------------
>>> a="vijayawada'
SyntaxError: unterminated string literal (detected at line 1)
>>> a="vijayawada"
>>> a[0:9]
'vijayawad'
>>> a[0:4]
'vija'
>>> a= "work until you succed"
>>> a[5:10]
'until'
>>> a[0:4]
'work'
>>> a[11:14]
'you'
>>> a[16:21]
'ucced'
>>> a[15:21]
'succed'
>>> a="codegnan it solutions"
>>> a[9:11]
'it'
>>> a[4:9]
'gnan '
>>> a[12:20]
'solution'
>>> a= "i am learning python"
>>> a[-15:-11]
'lear'
>>> a[-15:-12]
'lea'
>>> a[-15:-10]
'learn'
>>> a[-6:-1]
'pytho'
>>> a[-6:1]
''
>>> a[-6;]
SyntaxError: invalid syntax
>>> a[-6:]
'python'
