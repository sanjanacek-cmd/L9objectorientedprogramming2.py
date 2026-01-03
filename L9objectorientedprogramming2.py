class Dog():
    
    def __init__(self,name,colour,tail_length,eyecolour):
        self.name=name
        self.colour=colour
        self.tail_length=tail_length
        self.eyecolour=eyecolour


    def eating(self):
        print("the dog likes drinking soup")

    def playing(self):
        print("the dog loves playing catch")

#objects of a class
   
golden = Dog("goldy","brownish golden","15cm","green")
shizu = Dog("browny","brownish white","12cm","brown")

print(golden.name)
print(shizu.tail_length)

golden.playing()
shizu.eating()























































