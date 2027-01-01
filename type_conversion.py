'''
type convertion :
2 types
1.implicit type convrtion  ---> automatically converts 
2.explicit type convertion ---> manually using functions 
'''
#implicit type convertion 
a = 10
b = 2.5
result = a + b
print ("implicit convertion:", result)
print ("result type:",type(result))

#explicit type convertion 
num = 20 
decimal_num = float(num)
print ("explicit convertion:",decimal_num)
print ("convrted type:",type(decimal_num))

#examples for type convertion 
#1.string to integer 
a = 100
b = int(a)
print(b)
print(type(b))

#2.string to float 
a = 25.5
b = float(a)
print(b)
print(type(b))

#3.integer to string 
a = 50
b = str(a)
print(b)
print(type(b))

'''
4.important point
not every convertion is possible 

a = "HELLO"
b = int(a)
it is value error because hello cannot be converted into integer 
'''
