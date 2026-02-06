import random

class Cat:
    def __init__(self, name):
        self.name = name
        self.happiness = 30
        self.hunger = 15
        self.alive = True

    def to_eat(self):
        print("Time to eat")
        self.hunger -= 1.5
        self.happiness += 2

    def to_sleep(self):
        print("I will sleep")
        self.happiness += 3
        self.hunger += 1
        dying_chance = random.randint(0, 100) #шанс того, что умрет во сне.
        if dying_chance <= 0.1:
            self.alive = False
            print("Died while dreaming. Rest In Peace.")

    def to_fight(self):
        print("Street Fight with cat")
        self.happiness -= 5
        self.hunger += 2
        dying_chance = random.randint(0, 100) #шанс того, что умрет в драке.
        if dying_chance <= 0.3:
            self.alive = False
            print("Died in street fight. Rest In Peace.")

    def is_alive(self):
        if self.hunger > 30:
            print("Not enough food…")
            self.alive = False
        elif self.happiness <= 0:
            print("Desease…")
            self.alive = False
        elif self.hunger  < 1:
            print("Too much food…")
            self.alive = False

    def end_of_day(self):
        print(f"Happiness = {self.happiness}")
        print(f"Hunger = {round(self.hunger, 2)}")

    def live(self, day):
        day = "Day " + str(day) + " of " + self.name + " life "
        print(f"{day:=^50}")
        live_cube = random.randint(1, 3)
        if live_cube == 1:
            self.to_eat()
        elif live_cube == 2:
            self.to_sleep()
        elif live_cube == 3:
            self.to_fight()

Bars = Cat(name="Bars")

for day in range(365):
    Bars.live(day)
    Bars.end_of_day()
    Bars.is_alive ()
    if Bars.alive == False:
        break

#kot posle rojdeniya srazu dratsa idet...
