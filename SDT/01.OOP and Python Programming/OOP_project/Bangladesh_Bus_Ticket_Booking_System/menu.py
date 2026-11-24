class Menu:
    def __init__(self, system, admin):
        self.system = system
        self.admin = admin

    def admin_login(self):
        username = input("Enter username: ").strip()
        password = input("Enter password: ").strip()
        if self.admin.login(username, password):
            print("Logged sucessfull")
            self.admin_menu()
        else:
            print("wrong credential")

    def admin_menu(self):
        while True:
            print("\n========== ADMIN MENU ==========")
            print("1. Add Bus")
            print("2. View All Buses")
            print("3. Logout")

            choice = input("Enter your choice: ")

            if choice == "1":
                print("\n========== ADD NEW BUS ==========")
                number = input("Enter bus number: ").strip()
                route = input("Enter bus route: ").strip()
                try:
                    seats = int(input("Enter total seats: ").strip())
                    if seats <= 0:
                        print("Seats must be greater than zero!")
                        continue
                except ValueError:
                    print("Please enter a valid number!")
                    continue
                self.system.add_bus(number, route, seats)

            elif choice == "2":
                self.system.show_buses()

            elif choice == "3":
                print("Logging out...")
                break

            else:
                print("Invalid choice! Please try again.")

    def main_menu(self):
        while True:
            print("\n========== MAIN MENU ==========")
            print("1. Admin Login")
            print("2. Book Ticket")
            print("3. View Buses")
            print("4. Exit")

            choice = input("Enter your choice: ")

            if choice == "1":
                self.admin_login()

            elif choice == "2":
                bus_number = input("Enter bus number: ").strip()
                name = input("Enter your name: ").strip()
                phone = input("Enter phone number: ").strip()

                if not bus_number or not name or not phone:
                    print("All fields are required!")
                    continue

                self.system.book_ticket(bus_number, name, phone)

            elif choice == "3":
                self.system.show_buses()

            elif choice == "4":
                print("Thank you for using our system!")
                break

            else:
                print("Invalid choice! Please try again.")