# -----------------------------------------------------------------
# Assignment Name:      Final Online Exam
# Name:                 Carlos Gonzalez Bartolon
# -----------------------------------------------------------------


import datetime
from datetime import datetime, timedelta
from typing import final

class BikeRentals:
    def __init__(self, mountain=0, road=0, touring=0, stock = 0):
        # ===========================================================
        # Constructor Class that instantiates the Bike Rental Shop
        # ===========================================================
        self.mountain = mountain
        self.road = road
        self.touring = touring
        self.stock = stock
        self.daily_bikes_rented = 0
        self.daily_revenue = 0

    def displaystock(self):
        print("Current Bike Inventory: ")
        print(f"Mountain Bikes: {self.mountain}")
        print(f"Road Bikes: {self.road}")
        print(f"Touring Bikes: {self.touring}")
        return(self.mountain, self.road, self.touring)

    def rentBikeOnHourlyBasis(self, n, type_of_bike):
        # ==========================================
        # Rents a bike on hourly basis to a customer.
        # ==========================================

        if type_of_bike == "mountain":
            stock = self.mountain
        elif type_of_bike == "road":
            stock = self.road
        elif type_of_bike == "touring":
            stock = self.touring
        else:
            print("Invalid Bike Type, Please Choose Correct Bike!")
            return None

        # reject invalid input 
        if n <= 0:
            print("Number of bikes should be positive!")
            return None
        # do not rent bike is stock is less than requested bikes
        
        elif n > stock:
            print("Sorry! We have currently {} {} bikes available to rent.".format(stock, type_of_bike))
            return None
        # rent the bikes        
        else:
            now = datetime.now()                      
            print("You have rented a {} {} bike(s) on hourly basis today at {} hours.".format(n, type_of_bike,now.hour))
            print("You will be charged $5 for each hour per bike.")
            print("We hope that you enjoy our service.")

            if type_of_bike == "mountain":
                self.mountain -= n
            elif type_of_bike == "road":
                self.road -= n
            elif type_of_bike == "touring":
                self.touring -= n
                
            self.daily_bikes_rented += n
            return now
    def rentBikeonDailyBasis(self, n, type_of_bike):
        # ===========================================
        # Rents a bike on daily basis to a customer.
        # ===========================================

        if type_of_bike == "mountain":
            stock = self.mountain
        elif type_of_bike == "road":
            stock = self.road
        elif type_of_bike == "touring":
            stock = self.touring
        else:
            print("Invalid Bike Type, Please Choose Correct Bike!")
            return None

        # reject invalid input 
        if n <= 0:
            print("Number of bikes should be positive!")
            return None
        # do not rent bike is stock is less than requested bikes
        
        elif n > stock:
            print("Sorry! We have currently {} {} bikes available to rent.".format(stock, type_of_bike))
            return None
        # rent the bikes        
        else:
            now = datetime.now()                      
            print("You have rented a {} {} bike(s) on hourly basis today at {} hours.".format(n, type_of_bike,now.hour))
            print("You will be charged $20 per each day per bike.")
            print("We hope that you enjoy our service.")

            if type_of_bike == "mountain":
                self.mountain -= n
            elif type_of_bike == "road":
                self.road -= n
            elif type_of_bike == "touring":
                self.touring -= n
                
            self.daily_bikes_rented += n
            return now

    def rentBikeOnWeeklyBasis(self, n, type_of_bike):
        # ===========================================
        # Rents a bike on weekly basis to a customer.
        # ============================================

        if type_of_bike == "mountain":
            stock = self.mountain
        elif type_of_bike == "road":
            stock = self.road
        elif type_of_bike == "touring":
            stock = self.touring
        else:
            print("Invalid Bike Type, Please Choose Correct Bike!")
            return None

        # reject invalid input 
        if n <= 0:
            print("Number of bikes should be positive!")
            return None
        # do not rent bike is stock is less than requested bikes
        
        elif n > stock:
            print("Sorry! We have currently {} {} bikes available to rent.".format(stock, type_of_bike))
            return None
        # rent the bikes        
        else:
            now = datetime.now()                      
            print("You have rented a {} {} bike(s) on hourly basis today at {} hours.".format(n, type_of_bike,now.hour))
            print("You will be charged $60 for each week per bike.")
            print("We hope that you enjoy our service.")

            if type_of_bike == "mountain":
                self.mountain -= n
            elif type_of_bike == "road":
                self.road -= n
            elif type_of_bike == "touring":
                self.touring -= n
                
            self.daily_bikes_rented += n
            return now

    def returnBike(self, request):
        # ========================================
        # 1. Accept a rented bike from a customer
        # 2. Replensihes the inventory
        # 3. Return a bill
        # ========================================

        rentalTime, rentalBasis, numOfBikes, type_of_Bike, coupon = request
        bill = 0
        discount = 0
        finalbill = 0

        if rentalTime and rentalBasis and numOfBikes and type_of_Bike:
            if type_of_Bike == "mountain":
                self.mountain += numOfBikes
            elif type_of_Bike == "road":
                self.road += numOfBikes
            elif type_of_Bike == "touring":
                self.touring == numOfBikes

            now = datetime.now()
            rentalPeriod = now - rentalTime

            # hourly bill calculation
            if rentalBasis == 1:
                bill = round(rentalPeriod.seconds / 3600) * 5 * numOfBikes
                
            # daily bill calculation
            elif rentalBasis == 2:
                bill = round(rentalPeriod.days) * 20 * numOfBikes
                
            # weekly bill calculation
            elif rentalBasis == 3:
                bill = round(rentalPeriod.days / 7) * 60 * numOfBikes
            
            finalbill = bill

            # family discount calculation
            if (3 <= numOfBikes <= 5):
                print("You are eligible for Family rental promotion of 25% discount")
                discount *= finalbill * 0.25
                finalbill *= 0.75

            if coupon.endswith("***BBP"):
                print("You have received a 10% discount on your bill for the use of this coupon!")
                discount += finalbill * 10
                finalbill *= 0.9

            self.daily_revenue += finalbill
            print("Thanks for returning your bike. Hope you enjoyed our Service!")
            return bill, discount, finalbill
        
        else:
            print("Are you sure you rented a bike with us?")
            return None