class Student:
    def __init__(self,name,roll_no,room_no, hostel):
        self.name = name
        self.roll_no = roll_no
        self.room_no = room_no
        self.hostel = hostel

    def show(self):
        print(self.name)
        print(self.roll_no)
        print(self.room_no)
        print(self.hostel)

s1 = Student("Naveen",43,54,"Brahmaputra")
s1.show()