from abc import ABC,abstractmethod

class Ecommerce(ABC):

    @abstractmethod
    def product_list(self):

        pass

    @abstractmethod
    def add_to_cart(self):

        pass
    
    @abstractmethod
    def cart_summary(self):

        pass

    @abstractmethod
    def place_order(self):

        pass

class Amazon(Ecommerce):

    def product_list(self):

        print("Amazon product list method")

    def add_to_cart(self):

        print("Amazon add to cart method")

    def cart_summary(self):

        print("Amazon cart summary method")

    def place_order(self):

        print("Amazon place order method")

Amazon_instance = Amazon()

Amazon_instance.product_list()