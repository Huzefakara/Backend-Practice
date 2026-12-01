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


# def net_bill(amount ,tax ):
#     return amount+tax

# first_total=net_bill(500, 90)
# second_total=net_bill(1200, 216)
# print( first_total + second_total)





# ------------------------------------------------------------
# Topic: def, Parameters, Arguments, return vs print
# Write two functions:
# 1. apply_discount(price, discount) -> returns price - discount (do not print)
# 2. add_fee(amount, fee) -> returns amount + fee (do not print)

# Then:
# - call apply_discount(2000, 350) and store the result in after_discount
# - call add_fee(after_discount, 120) and store the result in final_amount
# - print final_amount

# Reply with only your code.

# def apply_discount(price, discount):
#     return price - discount

# def add_fee(amount, fee):
#     return amount + fee

# after_discount = apply_discount(2000, 350)
# final_amount = add_fee(after_discount, 120)
# print(final_amount)



# ------------------------------------------------------------
# Topic: def, Parameters, Arguments, return vs print
# Write a function that calculates how many items remain in stock after a sale.
# - It should take the starting stock and the quantity sold as inputs.
# - It should return the remaining stock rather than printing it.

# Then use the function twice for two different products (for example, starting stock 50 with 12 sold, and starting stock 30 with 9 sold), add both remaining counts together, and print the total remaining stock.

# Reply with only your code.



# def stock(starting_stock , sold):
#     return starting_stock-sold

# first_sale=stock(50 , 12)
# sec_sale=stock(30 , 9)

# print(first_sale+sec_sale)



# ------------------------------------------------------------
# Topic: def, Parameters, Arguments, return vs print
# Write a function that calculates the final price of an item after applying a percentage discount.
# - It should take the original price and the discount percentage (for example, 20 for 20%) as inputs.
# - It should return the final price after the discount (not print it).

# Then use your function on two different items, compare their final prices by printing whichever final price is higher, and also print the sum of both final prices.

# Reply with only your code.




# def final(price , percent):
#     price_off=(price*(percent/100))
#     return price - price_off

# price1 =final(200 , 8)
# price2 =final(920 , 10)
# print("First Price= ",price1)
# print("sec Price= ",price2)

# if price1>price2:
#     higher_price = price1
#     print(higher_price)
# else:
#     higher_price = price2
#     print(higher_price)

# print(price1+price2)



# ------------------------------------------------------------
# Topic: Default Values and Keyword Arguments
# Write a function that calculates the total cost of a movie ticket or service booking.
# - It should take a base price and an optional booking fee that defaults to 20.
# - It should return the total cost (base price plus booking fee).

# Call the function once without passing the fee so it uses the default, and once while passing a custom fee. Print both returned results.

# Reply with only your code.

# def movie_ticket(base_price , fee=20):
#     return base_price+fee
# print(movie_ticket(200))
# print(movie_ticket(300 , 30))




# ------------------------------------------------------------
# Topic: Default Values and Keyword Arguments
# Write a function that builds a formatted price tag for an item.
# - It should take an item name, a price, a currency symbol (defaulting to "$"), and a label suffix (defaulting to "").
# - It should return a string combining them cleanly, such as "$450 - Chair" or "$450 - Chair (Sale)".

# Call the function twice using keyword arguments so the argument order is intentionally mixed up in at least one call, and print both returned strings.

# Reply with only your code.


# def tag_maker(name , price , currency_symbol="$" , suffix=""): 
#     return currency_symbol,price , suffix , name
# print(tag_maker("chair" , 345 ," -"))




# ------------------------------------------------------------
# Topic: Local Variables, Basic Scope, and Reusable Functions
# Write a function that calculates the average of two numbers using a local variable inside the function, and returns that average.

# Call the function with two numbers, store the returned average in a variable outside the function, and print it.

# Reply with only your code.


# def avg (num1 , num2):
#     final_avg= (num1+num2)/2
#     return final_avg
# outside_avg=avg(34,54)

# print(outside_avg)



# ------------------------------------------------------------
# Topic: Local Variables, Basic Scope, and Reusable Functions
# Write two reusable functions:
# 1. One function that calculates the total cost of items given a unit price and quantity (with a default quantity of 1), storing the result in a local variable and returning it.
# 2. A second function that applies a flat discount to an amount using a local variable and returns the reduced amount.

# Call both functions in sequence so the output of the first feeds into the second, store the final result in a variable outside the functions, and print it.

# Reply with only your code.


# def total_cost(unit , quan=1):
#     sum = unit*quan
#     return sum

# def disc(amount , percentage):
#     final_amount = amount-amount*(percentage/100)
#     return final_amount

# price = total_cost(50 , 2)
# final_price= disc(price , 10)
# print(final_price)



# ------------------------------------------------------------
# Topic: Local Variables, Basic Scope, and Reusable Functions
# Write three small, reusable functions:
# 1. One that calculates a line subtotal from a unit price and quantity (default quantity 1).
# 2. One that calculates tax on a given amount using a default tax rate (for example, 0.18 for 18%).
# 3. One that combines a base amount and a tax amount into a final total.

# Use these functions for two different orders—passing keyword arguments for at least one call—and print the combined total of both orders.

# Reply with only your code.
# def subtotal(unit_price , quantity=1):
#     final_subtotal=unit_price*quantity
#     return final_subtotal

# def tax(total , rate=0.14):
#     tax_rate = total*rate
#     return tax_rate

# def final_total(subtotal , tax):
#     price = subtotal + tax
#     return price

# subtotal_price = subtotal(quantity=2 , unit_price=500)
# subtotal_price2 = subtotal(quantity=3 , unit_price=5300)
# tax_price = tax(subtotal_price)
# tax_price2 = tax(subtotal_price2 , rate=0.16)

# final_price1 = final_total(subtotal_price , tax_price)
# final_price2 = final_total(subtotal_price2 , tax_price2)

# print(final_price1 + final_price2)



# ------------------------------------------------------------
# Topic: Reading Errors, Print Debugging, and Simple assert Tests
# Write a function that calculates the average of a non-empty list of numbers and returns it.
# Then write at least two simple assert statements checking expected return values on sample lists.

# Reply with only your code.

def avg():
    num=[1,2 ,3 ,4, 5]
    total = 0
    assert num != 0 , "Enter a number bigger then 0"
    assert num == int , "Enter a whole number plss"

    for i in num:
        total = total+i
        return total/len(num)
    print(total)
avg()