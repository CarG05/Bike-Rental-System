# -----------------------------------------------------------------
# Assignment Name:      Final Online Exam
# Name:                 Carlos Gonzalez Bartolon
# -----------------------------------------------------------------

class Customer:
    def __init__(self):
        self._name = ""
        self._id_number = ""
        self.bikes = 0
        self.rentalBasis = 0
        self.rentalTime = 0
        self.bill = 0
        self.discount = 0
        self.finalbill = 0
        self.type_of_bike = ""
        self.coupon = ""
    
    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if not value.isalpha():
            raise ValueError("Name must contain only letters.")
        self._name = value

    @property
    def id_number(self):
        return self._id_number
    @id_number.setter
    def id_number(self, value):
        if not value.isdigit():
            raise ValueError("ID must be numeric.")
        self._id_number = value

    def requestBike(self):
        # ===================================================
        # Takes a request from the customer for a bike rental
        # ====================================================

        self.name = input("Enter Customer Name: ")
        self.id_number = input("Enter Customer ID: ")
        bikes = input("How many Bikes would you like to rent?: ")

        # implement logic for invalid input
        try:
            bikes = int(bikes)
        except ValueError:
            print("That's not a positive integer!")
            return -1
        if bikes < 1:
            print("Invalid input. Number of bikes should be greater than zero!")
            return -1

        self.type_of_bike = input("Enter Type of Bike (mountain/road/touring): ").lower()
        if self.type_of_bike not in ['mountain', 'road', 'touring']:
            print("Invalid Type of Bike! ")
            return -1

        basis = input("Please Enter Rental Basis (1-Hourly, 2-Daily, 3-Weekly): ")
        self.rentalBasis = int(basis)
        if self.rentalBasis not in [1, 2, 3]:
            raise ValueError("That is not a Rental Basis Here! ")

        self.coupon = input("'If' you have a coupon enter it here: ").strip()
        self.bikes = bikes
        return self.bikes

    def returnBike(self):
        # ==========================================================
        # Allows customers to return their bikes to the rental shop.
        # ===========================================================
        if self.rentalBasis and self.rentalTime and self.bikes and self.type_of_bike:
            return self.rentalTime, self.rentalBasis, self.bikes, self.type_of_bike, self.coupon  
        else:
            return 0,0,0, "", ""





