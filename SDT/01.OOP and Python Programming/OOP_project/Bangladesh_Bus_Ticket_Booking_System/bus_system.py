
from bus import Bus
from passenger import Passenger


class BusSystem:
    TICKET_FARE = 500

    def __init__(self):
        self.buses = []
        self.passengers = []

    def add_bus(self, number, route, seats):
        if not number or not route or seats <= 0:
            print("Invalid bus information!")
            return False
        for bus in self.buses:
            if bus.number.upper() == number.upper():
                print("Bus number already exists!")
                return False

        new_bus = Bus(number.upper(), route, seats)
        self.buses.append(new_bus)
        print(f"Bus {number.upper()} added successfully!")
        return True

    def book_ticket(self, bus_number, name, phone):
        if not bus_number or not name or not phone:
            print("Invalid passenger information!")
            return False

        if not phone.isdigit() or len(phone) != 11 or not phone.startswith("01"):
            print("Invalid phone number!")
            return False

        for bus in self.buses:
            if bus.number.upper() == bus_number.upper():

                if bus.available_seats() > 0:
                    bus.book_seat()

                    passenger = Passenger(name, phone, bus)
                    self.passengers.append(passenger)

                    total_fare = self.TICKET_FARE

                    print("Seat booked successfully!")
                    print(f"Ticket Fare: Tk. {total_fare}")
                    return True

                print("Sorry! No seats available.")
                return False

        print("Bus not found!")
        return False

    def show_buses(self):
        if not self.buses:
            print("No buses available.")
            return

        for bus in self.buses:
            print(bus)
            print("-" * 30)

    def show_passengers(self):
        if not self.passengers:
            print("No passengers registered.")
            return

        for passenger in self.passengers:
            print(passenger)
            print("-" * 30)
