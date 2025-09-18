def sum(a,b):
    s = a + b
    return s
a,b = 5,3
total = sum(a,b)
print(total)

if total != 8:
    print(f"Function works and the value is: {total} which is  equal to pre-defined \"Total: 8\"")
else:
    print(f"function failed the values are ({a},{b}) and \n the sum is: {total}")

#####################################################################################
#New Function with defult paramater
def cal_multiplication (c=1, d=1):
    formula = c * d
    return(formula)
c,d = 5,7
result = cal_multiplication(c,d)
print(result)

if result == 30:
    print("success")
elif result < 30:
    print("result is less")
else:
    print("result is greater")


######################################################
#length of list

city = ("clinton", "brandon", "pearl", "madison", "flowood")

def print_len(city):
    print(len(city))
print_len(city)

def print_list(city):
    for item in city:
        print(item, end=" ")

print_list(city)
print()
########################################
#factorial of n (n is the paramater)
n = int(input("please input the number: " ))
def cal_fact(n):
    fact = 1
    for i in range (1, n+1):
        fact *= i
    print(fact)
cal_fact(n)

#################################################
#currency conversion( usd to npr) 1usd = 138npr
usd_val = int(input("please enter your usd currency: " ))
def currency_convertor (usd_val):
    npr_val = usd_val * 138
    return(npr_val)
conversion = currency_convertor(usd_val)
print(f"the value of {usd_val}$ into npr currency is: {conversion} nrs")


#                               ***Recursion***
print ("recursion")
def show(x):
    if x == 0:
        return
    print(x)
    show(x+1)
    
show(5)