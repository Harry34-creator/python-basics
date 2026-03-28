import random
number=0
secret= random.randint(1, 100)
guess_count= 0
guess_limit= 5

while number != secret and guess_count< guess_limit:
    number=int(input("Enter a number"))
    guess_count += 1
    if number< secret:
       print("Number too low")
       
    elif number > secret:
      print("Number too high")

    
      
    if number != secret:
       remaining= guess_limit-guess_count
       print(f"wrong!You have {remaining}guess left")
if number == secret:
       print("you guessed right")
else:
       print(f"you lost the number is{secret}")


   
 