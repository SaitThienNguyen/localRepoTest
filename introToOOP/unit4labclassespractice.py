class Phone:
    def __init__(self, brand, model, unitCostPrice, unitSellingPrice, quantitySold=0):
        self.brand = brand
        self.model = model
        self.unitCostPrice = unitCostPrice
        self.unitSellingPrice = unitSellingPrice
        self.quantitySold = quantitySold

    def getUnitCostPrice(self):
        return self.unitCostPrice
    
    def getUnitSellingPrice(self):
        return self.getUnitSellingPrice
    
    def getQuantitySold(self):
        return self.quantitySold
    
    def setUnitCostPrice(self, costPrice):
        self.unitCostPrice = costPrice

    def setUnitSellingPrice(self, sellingPrice):
        self.unitSellingPrice = sellingPrice

    def setQuantitySold(self, sold):
        self.quantitySold = sold

    def calc_profit(self):
        return (self.unitSellingPrice - self.unitCostPrice) * self.quantitySold
    
    def __str__(self):
        return f'{self.brand} {self.model:>2} {self.unitCostPrice:>.2f} {self.unitSellingPrice:>.2f}  {self.quantitySold:>2}  {self.calc_profit():>.2f} '
    

def main():
    # Create three phone objects
    phone1 = Phone("Samsung", "Galaxy S24 Ultra", 1430.0, 1649.99)
    phone2 = Phone("Apple", "iPhone 15 Pro Max", 1559.0, 1749.99, 200)
    phone3 = Phone("Motorola", "Razr Plus", 745.0, 899.99, 150)
    print("Initial State:")
    print("Brand     Model               Cost Price Sell Price Qty Sold Base Profit")
    print("--------- ------------------- ---------- ---------- -------- -----------")
    print(phone1.__str__())
    print(phone2.__str__())
    print(phone3.__str__())

    phone1.quantitySold = 125
    #phone2.unitCostPrice = phone2.unitCostPrice + 74.45
    phone2.setUnitCostPrice(phone2.unitCostPrice + 74.45)
    phone3.unitSellingPrice = phone3.unitSellingPrice - 31.00
    print("After State:")
    print("Brand     Model               Cost Price Sell Price Qty Sold Base Profit")
    print("--------- ------------------- ---------- ---------- -------- -----------")
    print(phone1.__str__())
    print(phone2.__str__())
    print(phone3.__str__())


if __name__ == "__main__":
    main()