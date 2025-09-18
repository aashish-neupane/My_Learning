# years = 2
# months = 6.0
# print(f"the numbers of yesr is: {years} and months is: {months} .")
# print(type(months))
# print(type(years))
# total = years + months
# print(total)
# string = str(years)
# print(type(string))
# integer = int(string)
# total1= months + integer
# print(total1)


s = "123a"
if s.isdigit():
    print(int(s))   # Safe to convert
else:
    print("Not a valid integer string")
