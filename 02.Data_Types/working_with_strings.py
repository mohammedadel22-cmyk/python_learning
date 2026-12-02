# name = "mohamed"  # store str to variable
# age = 22  # store int to variable
# height = 1.80  # store float
# print(type(name), type(age))  # using built in functions type
# using built in function str to change the int to str
# print("Hi, my age is:" + str(age))
# age = str(age)
# checking the changinng in data type from int to str using built in fun called str
# print(type(age))
# print(len(name))  # using math built in fun to get the lenght of str
# using the count fun to detect the times that used in the text
# text = '''Mohamed is learning python.
# Mohamed is the grand delmondo de la python.
# Mohamed is the father of this language.
# '''
# applying the fun repalce on the phone number to remove the minus numbers
# print(text.count('Mohamed'))
# phone = "195-15-184"
# print(phone.replace("-", ""))
# python challange
# number = '+49 (176) 123-4567'
# print(number.replace('+', '00').replace(' ',
#      '').replace('(176)', '176').replace('-', ''))
# transformation
# getting the firat name variable from user
#first_name = input("enter your first name:\n")
# getting the second name variable from user
#second_name = input('enter your second name:\n')
# adding the two variables in one variable
#full_name = first_name + ' ' + second_name
#print('hi, ', full_name, 'i am trying to assign two strings in one variable.')
#using the print(f) format 
#name= 'mohamed' 
#age= 22
#s_student=True
#print(f"Iam {name},my age is {age},and my current student status is {is_student}")
#index and slicing
#name= 'mohamed'
#print(name[1:5:2])
#print(name[:7])
#print(name[:-1])
#strip function 
#name= input('enter your name :\n')
#print(f'hi,{name.strip('8*')}')
#python challange
#data= '968-Maria, ( D@t@ Engineer );; 27y  '
#print(f'name: {data[4:9].lower()}', data.replace(',','|').replace(';;','|').replace('@','a').replace('y','').replace('(','').replace(')',''))
#name='968-Maria,'
#role= '( D@t@ Engineer );;'
#age=  27
#print(f'name: ',name[4:9].lower().strip(), '|' ,'role: ',role.lower().replace('@','a').replace(';;','').replace('(','').replace(')','').strip(), ' | ' ,'age: ',age)
#searching for string 
#phone1 = "+20-1090-32-5016"
# startswith() returns True/False: does the string begin with "+20"?
#print(phone1.startswith("+20"))  # True

#phone2 = "+20-1090-32-5016"
# find() returns the index of the first match (counting from 0), or -1 if not found
# phone1.find('+') -> 0, so phone1[0:] is the whole string
#print(phone1.find('+'), phone1[phone1.find('+'):])  # 0 +20-1090-32-5016
# find("10") -> 4 (first "10" is in "1090"), so the slice starts there
#print(phone2[phone2.find("10"):])  # 1090-32-5016

#email = 'mohamedadel@gmail.com'
# endswith() checks the end of the string
#print(email.endswith('gmail.com'))  # True
# 'mohamedadel' is 11 characters, '@' is at index 11, so 'gmail.com' starts at 12
#print(email.find('gmail.com'))  # 12

# "in" checks if a piece of text exists anywhere in the string
#print('@' in phone1)  # False
#validation
#name= 'mohamed '
#print(name.strip().isalpha())
#phone='011144'
#print(phone.isnumeric())