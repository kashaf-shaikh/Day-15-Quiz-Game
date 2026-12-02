#Creation of class.
# class Car:
#     pass
#
# bmw = Car()
# bmw.speed = 220
# bmw.price = "1 lakhs"
#
# lambo = Car()
# lambo.speed  = 200
# lambo.price = "2 lakhs"
#
# print(bmw.speed)
# print(lambo.price)

class Car:
    def __init__(self,seats,speed):
        self.seat = seats
        self.speed = speed

    def enter_race_mode(self):
        self.seat = 2

bmw = Car(4,400)
print(bmw.seat)
bmw.enter_race_mode()
print(bmw.seat)