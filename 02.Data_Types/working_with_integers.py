import math
import random
# price = 35.555
#print(round(price))
# name= input("Enter your name: ")
# print("Hello " + name + "!")
# using floor function inorder to floor the price to the least integar number
#print(math.floor(price))

# using the ceil function to make the price up to the highest integar number
#print(math.ceil(price))
# using function round and assigne the 0. number i want to be executed
#print(round(price, 2))
# using the function trunc to remove any decimals and keeping the whole number
#print(math.trunc(price))
# using random & rabdint functions
#print(random.random())  # this will generate random float and decimal numbers
# this will generate random integers from 1:8 the function randint can take arguments while randiom can not
#print(random.randint(1, 8))
# Validation
#x = 7.0
#print(x.is_integer())

#y = 7.5
#print(y.is_integer())


#print(isinstance(price, float))
# the function in this case returns false because x is stored in the memory as an float
#print(isinstance(x, int))
#pythom challange 
x=random.randint(1,100)
print('the random number =',x)
x/=2
x=x.is_integer()
print('even check=',x) 