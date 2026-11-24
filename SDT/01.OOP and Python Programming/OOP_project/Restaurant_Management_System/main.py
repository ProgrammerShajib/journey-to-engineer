from food_item import FoodItem
from menu import Menu
from restaurent import Restaurent
from users import Customer, Admin,Employee
from orders import Order

mamar_restaurent = Restaurent("Mamar Restaurent")

def customer_menu():
    name = input("Enter Your Name: ")
    email = input("Enter Your Email: ")
    phone = input("Enter Your Phone: ")
    address = input("Enter Your Address: ")
    customer = Customer(name=name, email=email, phone=phone, address=address)

    while True:
        print(f"Wellcome {customer.name}!1")
        print(f"1. View Menu")
        print(f"2. Add item to cart")
        print(f"3. View cart")
        print(f"4. PayBill")
        print(f"5. Exit")

        choice = int(input("Enter your Choice between 1 - 5 : "))
 
        if choice == 1:
            customer.view_menu(mamar_restaurent)
        elif choice == 2:
            item_name = input("Enter item name: ")
            item_quantity = int(input("Enter item quantity: "))
            customer.add_to_cart(mamar_restaurent,item_name, item_quantity)
        elif choice == 3:
            customer.view_cart()
        elif choice == 4:
            customer.pay_bill()
        elif choice == 5:
            break
        else:
            print("Invalid Input")



def admin_menu():
    name = input("Enter Your Name: ")
    email = input("Enter Your Email: ")
    phone = input("Enter Your Phone: ")
    address = input("Enter Your Address: ")
    admin = Admin(name=name, email=email, phone=phone, address=address)

    while True:
        print("*****************")
        print(f"Wellcome {admin.name}!")
        print(f"1. Add New Item")
        print(f"2. Add New Employee")
        print(f"3. View Employee")
        print(f"4. View Items")
        print(f"5. Delete Items")
        print(f"6. Exit")

        choice = int(input("Enter your Choice between 1 - 5 : "))
 
        if choice == 1:
            item_name = input("Enter the Item Name: ")
            item_price = int(input("Enter Item Price: "))
            item_quantity = int(input("Enter Item quantity: "))
            item = FoodItem(item_name , item_price, item_quantity)
            admin.add_new_item(mamar_restaurent, item)

        elif choice == 2:
             name = input("Enter employee Name: ")
             phone = input("Enter employee phone: ")
             email = input("Enter email: ")
             age = int(input("Enter age: "))
             salary = int(input("Enter salary: "))
             designation =input("Enter designation: ")
             address = input("Enter address: ")
             employee = Employee(name, phone, email, address, age, designation,salary)
             admin.add_employee(mamar_restaurent, employee)

        elif choice == 3:
             admin.view_employee(mamar_restaurent)

        elif choice == 4:
            admin.view_menu(mamar_restaurent)

        elif choice == 5:
            item_name = input("Enter item nam: ")
            admin.remove_item(mamar_restaurent, item_name)

        elif choice == 6:
            break
        else:
            print("Invalid Input")


while True:
    print("Wellcome!")
    print("1. Customer")
    print("2. Admin")
    print("3. Exit")
    choice = int(input("Enter your choice 1-3 : "))
    if choice == 1:
        customer_menu()
    elif choice == 2:
        admin_menu()
    elif choice == 3:
        break
    else:
        print("Invalid input!!")