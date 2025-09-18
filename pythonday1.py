name = "Aashish"
age = 30
address = "Clinton, MS"
Year = 2025

print (f"my name is {name + " Neupane"} and i will be {age + 1}  years next year. \n I live in {address} \t and this is {Year}")
print("Hello")

char = ord("e")
print(char)

char = chr(77)
print(char)

count  = 0

while count < 10:
    print(count)
    count += 1

else:
    print('loop ended')


list = [1,2,3,4,5,6,7]
print("length of list")

print(len( list))
print(list[0::2])
print(list[-1])
print(list[3:6])

list1 = [8,9,7]
print (list + list1)

print (list[2:5]+ list1[0:2])

list1[1]= 11
print (list1)

my_list = ['apple', 'banana', 'cherry']

print(my_list)

my_list.append('mango')
print(my_list)

my_list.remove('banana')

print(my_list)
print('newlist')
newlist= (list + list1 + my_list)
print(newlist)
print(len(newlist))

my_list.extend("cat")
print(my_list)

my_list.insert(1,"rat")
print(my_list)
clear_list = [22,33,44,55,66,77]
print(clear_list)
clear_list.clear()
print(clear_list)