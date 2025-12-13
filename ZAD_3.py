class Property:
    def __init__(self, area: float, rooms: int, price: float, address: str):
        self.area = area
        self.rooms = rooms
        self.price = price
        self.address = address
    def __str__(self):
        return f'Właściwości: Powierzchnia: {self.area} m², Pokoje: {self.rooms} , Cena: {self.price} PLN, Adress: ul.{self.address}'
class House(Property):
    def __init__(self, area: float, rooms: int, price: float, address: str, plot: int):
        super().__init__(area, rooms, price, address)
        self.plot = plot
    def __str__(self):
        property_house= super().__str__()
        return f'DOM: {property_house},Rozmiar działki: {self.plot} m²'

class Flat(Property):
     def __init__(self, area: float, rooms: int, price: float, address: str, floor: int):
         super().__init__(area, rooms, price, address, )
         self.floor = floor
     def __str__(self):
        house_info= super().__str__()
        return f'MIESZKANIE: {house_info},Piętro: {self.floor}'


house_1= House(185.0, 6, 1000000,"krakowska",4)

flat_2 = Flat(100,5, 550000, "Lawendowa", 3)


print(house_1)
print(flat_2)
