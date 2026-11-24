from abc import ABC
from orders import Order
class User(ABC):
    def __init__(self, name, phone, email, address):
        self.name = name
        self.phone = phone
        self.email = email
        self.address = address

class Customer(User):
    def __init__(self, name, phone, email, address):
        super().__init__(name, phone, email, address)
        self.cart = Order()

    def view_menu(self, restaurent):
        restaurent.menu.show_menu()

    def add_to_cart(self, restaurent, item_name, quantity):
        item = restaurent.menu.find_item(item_name)
        if item:
            if quantity > item.quantity:
                print("Item quantity exceeded!")
            else:
                item.quantity = quantity
                self.cart.add_item(item)
                print("Item added")
        else:
            print("Item not found")

    def view_cart(self):
        print("***View Cart***")
        print("Name\tPrice\tQuantity")
        for item,quantity in self.cart.items.items():
            print(f"{item.name}\t {item.price}\t{quantity}")
        print(f"Total Price: {self.cart.total_price}")


    def pay_bill(self):
        print(f"Total Price {self.cart.total_price} paid successfully.")
        self.cart.clear()


class Employee(User):
    def __init__(self, name, phone, email, address, age, designation,salary):
        super().__init__(name, phone, email, address)
        self.age = age
        self.designation = designation
        self.salary = salary


class Admin(User):
    def __init__(self, name, phone, email, address):
        super().__init__(name, phone, email, address)
         
    def add_employee(self, Restaurent, employee):
        Restaurent.add_employee(employee)

    def view_employee(self,Restaurent):
        Restaurent.view_employee()

    def add_new_item(self, Restaurent, item):
        Restaurent.menu.add_menu_item(item)

    def remove_item(self, Restaurent, item):
        Restaurent.menu.remove_item(item)

    def view_menu(sel,restaurent):
        restaurent.menu.show_menu()

 

 
 
 
# ma_baba = Restaurent("Ma-Babar Dowa")

# item1 = FoodItem("Mango", 250,10)
# item2 = FoodItem("Mixer", 30,10)
# # menu1 = Menu()
# admin = Admin("Sajib","sajib@gmail.com",12345678,"Dhaka")

# admin.add_new_item(ma_baba,item1)
# admin.add_new_item(ma_baba,item2)
# # menu1.show_menu()

# customer1 = Customer("Rakib", "rakib@gmail.com",12436657,"Cox's Bazar")
# customer1.view_menu(ma_baba)


# item_name = input("Enter item name: ")
# item_quantity = int(input("Enter Item Quantity: "))
# customer1.add_to_cart(ma_baba,item_name, item_quantity)

# customer1.view_cart()
 
        