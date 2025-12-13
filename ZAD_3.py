class Property:
    def __init__(self, area: float, rooms: int, price: float, address: str):
        self.area = area
        self.rooms = rooms
        self.price = price
        self.address = address
    def __str__(self):
        return f'"Właściwości:" {self.area} , {self.rooms} , {self.price} , {self.address}'
class House(Property):
    def __init__(self, area: float, rooms: int, price: float, address: str, plot: int):
        super().__init__(area, rooms, price, address)
        self.plot = plot
    def __str__(self):
        property_house= super().__str__()
        return f'{property_house},{self.plot}'

class Flat(Property):
     def __init__(self, area: float, rooms: int, price: float, address: str, floor: int):
         super().__init__(area, rooms, price, address, )
         self.floor = floor
     def __str__(self):
        house_info= super().__str__()
        return f'{house_info},{self.floor}'


house_1= House(185.0, 6, 100000,"krakowska",4)

flat_2 = Flat(100,5, 550000, "Lawendowa", 3)


print(house_1)
print(flat_2)
