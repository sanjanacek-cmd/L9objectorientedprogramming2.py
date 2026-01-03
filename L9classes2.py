class Car():

    def __init__(self,name,colour,max_speed,length):
        self.name=name
        self.colour=colour
        self.max_speed=max_speed
        self.length=length

    def reving(self):
        print("vroom-vroom")

    def lights(self):
        print("blink-blink")

#objects of a class

honda = Car("moover","metalic gold","110kph","2meters")
lambo = Car("speedy","green","200kph","1.5meters")

print(lambo.colour)
print(honda.max_speed)

lambo.reving()
honda.lights()
































































