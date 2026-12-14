class Car:
    def __init__(self, make, model, sticker_price):
        self.make = make
        self.model = model
        self.sticker_price = sticker_price

    def get_make(self):
        return self.make

    def get_model(self):
        return self.model

    def get_sticker_price(self):
        return self.sticker_price

    def discount_price(self):
        return 0.90 * self.sticker_price


class Sportcar(Car):
    def __init__(self, make, model, sticker_price,
                 wheels='N', engine='N', interior='N'):
        
        super().__init__(make, model, sticker_price)
        
        self.wheels = wheels.upper()
        self.engine = engine.upper()
        self.interior = interior.upper()

    def sport_wheels(self):
        return 1000.00 if self.wheels == 'Y' else 0.00

    def sport_engine(self):
        return 3000.00 if self.engine == 'Y' else 0.00

    def sport_interior(self):
        return 2000.00 if self.interior == 'Y' else 0.00

    def updated_price(self):
        return (self.discount_price() + self.sport_wheels()
                + self.sport_engine() + self.sport_interior())

#NOT FUNCTIONS CODE#######################################################
camry = Car('Toyota', 'Camry',22000)
civic = Car('Honda','Civic', 22500)
cars = [camry, civic]

print("--- Cars ---")
for car in cars:
    print(f"{car.get_make()} {car.get_model()}")
    print(f"  Sticker price:   ${car.get_sticker_price():,.2f}")
    print(f"  Discount price:  ${car.discount_price():,.2f}\n")

lambo = Sportcar("Lamborghini", "Aventador", 1000000, 'y','y','n')
mclaren = Sportcar('McLaren','720s',2500000, 'n','y','y')
ferrari = Sportcar('Ferrari','LaFerrari', 3000000, 'y','y','y')
sportcars = [lambo, mclaren, ferrari]

print("--- Sportcars ---")

for scar in sportcars:
    print(f"{scar.get_make()} {scar.get_model()}")
    print(f"  Sticker price:   ${scar.get_sticker_price():,.2f}")
    print(f"  Discount price:  ${scar.discount_price():,.2f}")
    print(f"  Price w/ options:    ${scar.updated_price():,.2f}\n")
