class Passenger:
    def __init__(self, name, phone, bus):
        self.name = name
        self.phone = phone
        self.bus = bus

    def __str__(self):
        return (
            f"Passenger Name: {self.name}\n"
            f"Phone: {self.phone}\n"
            f"Bus Number: {self.bus.number}\n"
            f"Bus Route: {self.bus.route}"
        )