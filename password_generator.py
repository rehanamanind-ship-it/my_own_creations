import random
import sys

def password_generator(num):
     """it asks you for the number of the length of the password you type it and it gives you the password"""
     letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
     letter_upper = [letter_upper.upper() for letter_upper in letters ]
     numbers = ['1', '2', '3', '4', '5', '6', '7', '8', '9', '0']
     symbols = ['!', '@', "#", '$', '%', '^', '&', '*', '(', ')', '-', '=', '+', '[', ']', ';', ':', '?', '/', '<', '>']
    
     mixed = ''.join(random.choices(letters + letter_upper + numbers + symbols, k=num))

     
     return mixed

input1 = None or 0
try:
     input_num = int(input('write the passwprd length please'))
     input1 = input_num
except ValueError :
     print('try again')     
     sys.exit(1)
print(help(password_generator))
print(f'the password is: \n\t{password_generator(input1)}')
