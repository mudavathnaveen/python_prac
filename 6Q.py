# Q6: convert celsius to fahrenheit
class Temp:
    def convert(self, c):
        return (c*9/5)+32

t = Temp()
print(t.convert(0))