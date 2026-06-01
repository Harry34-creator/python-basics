# even odd number checker
number= int(input("Enter a number "))
if number % 2 ==0:
    print("even number")
else:
    print("odd number")

#password checker
password="ilovepython"
while True:
    pin=input("Enter password:")
    if pin == password:
        print("Access granted")
        break
    else:
        print("WRONG PASSWORD!TRY AGAIN")
#shopping cart tool
cost=[]
for i in range(5):
    priceof_items=int(input(f"Enter prices of your items{i+1}:"))
    cost.append(priceof_items)
totalcost= sum(cost)
print(f"YOUR TOTAL COST IS{totalcost}")
print("Thankyou for shopping with us")

#fizzbuzz
while True:
    number=int(input("Enter a number between 1 and 50"))
    if number < 1 or number >50:
     print("ERROR!ENTER A VALID NUMBER ")
    elif number % 3==0 and number % 5 ==0:
        print("FizzBuzz")
        break
    elif number % 3==0:
        print("Fizz")
        break
    elif number %5 == 0:
        print("Buzz")
        break
    else:
        print(number)
        break
    #list sum and average
numbers=[70,67,78,43,45,86,46,34]
a=sum(numbers)
print(f"The sum of numbers is {a}")
average=float(a/len(numbers))
print(f"The average of the numbers is {average}")

#loop through a list of numbers and print the square of each number
num=[34,45,67,89,23]
for num in num:
    print(num**2)

#print all items in a list
fruits=["mangoes","oranges","bananas","grapes"]
for fruit in fruits:
    print(fruit)
#filter out even numbers from a list
digits=[45,87,90,44,22,252,678,646,789]
even_numbers=[]
for digit in digits:
    if digit % 2 == 0:
        even_numbers.append(digit)      
print(f"The even numbers are {even_numbers}")

#loop through a dictionary
students={"Mary":89,"Faith":56,"James":98,"John":67}
for student,score in students.items():
    print(f"{student} scored {score}")   

item_prices={"chair":6000,"table":4000,"sofa":15000,"bed":20000}
highest_price= max(item_prices.values())
for item,price in item_prices.items():
    if price == highest_price:
        print(f"The most expensive item is {item} with a price of {price}")  

#map increase by 10%
prices=[100,200,300,400,500]    
def increase_price(price):
    return price * 1.1
new_prices=list(map(increase_price, prices))
print(new_prices)   

#convert a list of strings to uppercase using map 
countries=["kenya","uganda","tanzania","rwanda"]
def to_uppercase(country):
    return country.upper()
uppercased_countries=list(map(to_uppercase, countries))
print(uppercased_countries)  

#square a list of numbers using map
numbers=[1,2,3,4,5]
def square(number):
    return number ** 2
squared_numbers=list(map(square, numbers))
print(squared_numbers)  
#nested loop with list
matrix=[[1,2,3],[4,5,6],[7,8,9]]
for row in matrix:
    for element in row:
        print(element)

        #count frequency of items

cities=["Nairobi","Mombasa","Nairobi","Kisumu","Mombasa","Nairobi"
"Kisumu","Mombasa","Nairobi"]
frequency={}
for item in cities:
    if item in frequency:
        frequency[item] += 1
    else:
        frequency[item] = 1
print(frequency)
#student grade system
score=int(input("Enter your score:"))
if score >=80 and score <=100:
    print("Grade A")
elif score >=70 and score <=79:
    print("Grade B")            
elif score >=60 and score <=69:
    print("Grade C")
elif score >=50 and score <=59:
    print("Grade D")
else:    print(" Fail")

#Reverse a string manually
word=input("Enter a word")
reversed_word=""
for char in word:
    reversed_word= char + reversed_word
print(f"The reversed word is {reversed_word}")      
 #sum of numbers
numbers=int(input("Enter a number"))
total=0
for i in range(1, numbers + 1):
    total += i
print(f"The sum of numbers from 1 to {numbers} is {total}")


#filter even numbers from alist
marks=[45,66,43,22,223,674,849,939,890,342,234,433,22]
even_marks=[]
for mark in marks:
    if mark % 2 == 0:
        even_marks.append(mark)
print(f"The even marks are {even_marks}")

#SIMPLE CALCULATOR
def add(x, y):
    return x + y    

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    return x / y

print("Select operation.")
print("1.Add")
print("2.Subtract")
print("3.Multiply")
print("4.Divide")           
while True:
    choice = input("Enter choice(1/2/3/4):")
    if choice in ('1', '2', '3', '4'):
        num1 = float(input("Enter first number:"))
        num2 = float(input("Enter second number:"))
        if choice == '1':
            print(f"{num1} + {num2} = {add(num1, num2)}")
        elif choice == '2':
            print(f"{num1} - {num2} = {subtract(num1, num2)}")
        elif choice == '3':
            print(f"{num1} * {num2} = {multiply(num1, num2)}")
        elif choice == '4':
            print(f"{num1} / {num2} = {divide(num1, num2)}")
        break
    else:
        print("Invalid input")

        #print numbers from 1 to n
n=int(input("Enter a number"))
for i in range(1, n + 1):
    print(i)
    #sum of a list using loop
num=[34,45,67,89,23]
total=0
for n in num:
    total += n
print(f"The sum of the numbers is {total}") 

#menu based banking system
balance=1000
while True:
    print("Welcome to the bank")
    print("1.Deposit")
    print("2.Withdraw")
    print("3.Check Balance")
    print("4.Exit")
    choice=input("Enter your choice(1/2/3/4):")
    if choice == '1':
        amount=float(input("Enter amount to deposit:"))
        balance += amount
        print(f"Your new balance is {balance}")
    elif choice == '2':
        amount=float(input("Enter amount to withdraw:"))
        if amount > balance:
            print("Insufficient funds")
        else:
            balance -= amount
            print(f"Your new balance is {balance}")
    elif choice == '3':
        print(f"Your current balance is {balance}")
    elif choice == '4':
        print("Thank you for banking with us!")
        break
    else:
        print("Invalid input")  
