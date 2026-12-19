
#M15P2: Car & Sportcar Inheritance

#Base Class
class Car:

    def __init__(self, make, model, sticker_price):
        self.make = make
        self.model = model
        self.sticker_price = sticker_price

    #Function to compute discount price
    def discount_price(self):
        price = self.sticker_price * 0.90
        return price


#Derived Class
class Sportcar(Car):

    def __init__(
        self, make, model, sticker_price,
        sport_wheels, sport_engine, sport_interior
    ):
        super().__init__(make, model, sticker_price)

        self.sport_wheels = sport_wheels
        self.sport_engine = sport_engine
        self.sport_interior = sport_interior

    #Function for sport wheels
    def compute_sport_wheels(self):
        if self.sport_wheels == "Y":
            return 1000.00
        else:
            return 0.00

    #Function for sport engine
    def compute_sport_engine(self):
        if self.sport_engine == "Y":
            return 3000.00
        else:
            return 0.00

    #Function for sport interior
    def compute_sport_interior(self):
        if self.sport_interior == "Y":
            return 2000.00
        else:
            return 0.00

    #Function to compute updated price
    def updated_price(self):
        price = self.discount_price()

        price = price + self.compute_sport_wheels()
        price = price + self.compute_sport_engine()
        price = price + self.compute_sport_interior()

        return price


#"Input"
car1 = Car("Toyota", "Camry", 30000.00)
car2 = Car("Honda", "Civic", 25000.00)

sportcar1 = Sportcar(
    "Ford", "Mustang", 45000.00,
    "Y", "Y", "Y"
)

sportcar2 = Sportcar(
    "Chevrolet", "Camaro", 40000.00,
    "Y", "N", "N"
)

#Process
car_price1 = car1.discount_price()
car_price2 = car2.discount_price()

sportcar_price1 = sportcar1.updated_price()
sportcar_price2 = sportcar2.updated_price()

#Output
print("Car and Sportcar Price Report")
print("-" * 30)

print("Make:", car1.make)
print("Model:", car1.model)
print("Sticker Price:", f"${car1.sticker_price:.2f}")
print("Discount Price:", f"${car_price1:.2f}")
print()

print("Make:", car2.make)
print("Model:", car2.model)
print("Sticker Price:", f"${car2.sticker_price:.2f}")
print("Discount Price:", f"${car_price2:.2f}")
print()

print("Make:", sportcar1.make)
print("Model:", sportcar1.model)
print("Sticker Price:", f"${sportcar1.sticker_price:.2f}")
print("Sport Wheels:", sportcar1.sport_wheels)
print("Sport Engine:", sportcar1.sport_engine)
print("Sport Interior:", sportcar1.sport_interior)
print("Updated Price:", f"${sportcar_price1:.2f}")
print()

print("Make:", sportcar2.make)
print("Model:", sportcar2.model)
print("Sticker Price:", f"${sportcar2.sticker_price:.2f}")
print("Sport Wheels:", sportcar2.sport_wheels)
print("Sport Engine:", sportcar2.sport_engine)
print("Sport Interior:", sportcar2.sport_interior)
print("Updated Price:", f"${sportcar_price2:.2f}")

print("-" * 30)
