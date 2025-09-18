#list
data = [12, 34, 45, 56, 67, 78, 89, 90]
print(type(data))
print(data)
print(data[2::2])
print(data[-5])
print(data[-7:-1])
data.append(1)
print(data)
print(data.sort())
print(data)
print(data.sort(reverse=True))
print(data)
print(data.reverse())
print(data)
data.insert(0,5)
print(data)
data.remove(1)
data.pop(0)
print(data)


#store movies name into tuple!
FavMovies = []
movie1 = input("enter your fav movie1: ")
movie2 = input("enter your fav movie2: ")
FavMovies.append(input("enter your fav movie3: "))

FavMovies.append(movie1)
FavMovies.append(movie2)


print(FavMovies)


#check if list contains palindrome (data is similar when reading from front side and backside)
list1 = [1,2,1]
list2 = [1,2,3]

copy_list1 = list1.copy()
copy_list1.reverse()

if copy_list1 == list1:
    print("the data in list1 is Palindrome")
else:
    print("the data in list1 is not Palindrome")


copy_list2 = list2.copy()
copy_list2.reverse()

if copy_list2 == list2:
    print("the given data in list2 is Palindrome")
else:
    print("the data in list2 is not Palindrome")



mylist = [ "a", "d", "f", "c", "b", "a", "d" ]

print(mylist.count("a"))
occ = mylist.count("d")
print(f"the number of occurance of alphabet \"d\" is: {occ}")

mylist.sort()
print(f"the sorted \"mylist\" is: {mylist}")
print(mylist)

mylist_copy = mylist.copy()
mylist_copy.reverse()
print(f"the reversed mylist is: {mylist_copy}")

if (mylist == mylist_copy):
    print("both data set are same")

else:
    print("original and copy data set are different")