# Book(name,author,price)

class Book:

    def __init__(self,name,author,price):

        self.name = name

        self.author = author

        self.price = price

    def display_book(self):

     print(self.name,self.author,self.price)

    def __str__(self):
       
       return self.name

book_instane = Book("goat_life","banyamin",560)

book_instane.display_book()

print(book_instane)