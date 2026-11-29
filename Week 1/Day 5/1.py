# Topic: def
# def say_hello():
#     print("Hello")

# say_hello()



# Topic: Parameters and Arguments
# def greet(name):
#     print(name)
# greet("Huzefa")



# Topic: return vs print
# def add(a , b):
#  result = a + b
#  return result

# print(add(5 , 6))


# Topic: return vs print
# def square(num):
#     result = num * num
#     return result
# print(square(88))


# Topic: def, Parameters, Arguments, return vs print
# Write a function named net_bill that:
# - accepts two parameters: amount and tax
# - returns amount + tax (do not print inside the function)

# Then:
# - call net_bill(500, 90) and store the returned value in first_total
# - call net_bill(1200, 216) and store the returned value in second_total
# - print first_total + second_total

# Reply with only your code.


def net_bill(amount ,tax ):
    return amount+tax

first_total=net_bill(500, 90)
second_total=net_bill(1200, 216)
print( first_total + second_total)
