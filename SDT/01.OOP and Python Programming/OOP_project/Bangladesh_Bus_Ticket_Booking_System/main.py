from bus_system import BusSystem
from admin import Admin
from menu import Menu

system = BusSystem()
admin = Admin("admin", "1234")

menu = Menu(system, admin)

menu.main_menu()