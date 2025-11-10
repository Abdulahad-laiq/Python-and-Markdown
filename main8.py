                # Practice -3 "Dunder Function"


class Order:
    def __init__(self, item, price):
        self.item = item
        self.price= price

    def __gt__(self,ordr2):             # gt = greater than
        return self.price > ordr2.price
    
ordr1 = Order("chips", 20)
ordr2 = Order("Tea", 15) 

print(ordr1 > ordr2)  # This will return True because 20 > 15