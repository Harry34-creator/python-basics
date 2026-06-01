class book:
    def __init__(self,title,author,price):
        self.title=title
        self.author=author
        self.price=price

    def display_details(self):
        print(f"The title of the book is {self.title}, the author is {self.author} and the price is {self.price}.Discount is {self.apply_discount},rating is {self.rate_book},rename is {self.rename_book}")

    def apply_discount(self,percentage):
        discount_amount=self.price*(percentage/100)
        self.price-=discount_amount
        print(f"The price after applying a {percentage}% discount is: {self.price}")

    def rename_book(self,new_title):
        self.title=new_title
        print(f"The book has been renamed to: {self.title}") 

    def rate_book(self,rating):
        if 1<=rating<=5:
            print(f"The book '{self.title}' has been rated {rating} out of 5.")
        else:
            print("Invalid rating. Please provide a rating between 1 and 5.")

    

       
       

book1=book("The Titanic","John Doe",500)
book2=book("Ego is the Enemy","Ryan Holiday",300)
book3=book("The Alchemist","Paulo Coelho",400)
book1.apply_discount(10)
book1.rate_book(4)
book1.display_details()
