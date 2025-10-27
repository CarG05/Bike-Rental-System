# -----------------------------------------------------------------
# Assignment Name:      Final Online Exam
# Name:                 Carlos Gonzalez Bartolon
# -----------------------------------------------------------------

from BikeRental import BikeRentals
from Customer import Customer
from datetime import datetime, timedelta

# ================================================
# Main
# ================================================

shop = BikeRentals(mountain = 10, road = 10, touring = 10)
customers = []

while True:
    print("------Bike Rental Shop----------")
    print("1. New Customer Rental")
    print("2. Rental Return")
    print("3. Show Inventory")
    print("4. End of Day Report")
    print("5. Exit Program")

    choice = input("Please Enter A Choice (1-5): ")

    if choice == '1':
        customer = Customer()
        if customer.requestBike() != -1:
            now = None
            if customer.rentalBasis == 1:
                now = shop.rentBikeOnHourlyBasis(customer.bikes, customer.type_of_bike)
            elif customer.rentalBasis == 2:
                 now = shop.rentBikeonDailyBasis(customer.bikes, customer.type_of_bike)
            elif customer.rentalBasis == 3:
                 now = shop.rentBikeOnWeeklyBasis(customer.bikes, customer.type_of_bike)
            if now:
                 customer.rentalTime = now
                 customers.append(customer)
                 print("Your Rental Checked Out!")
                 print("---------------------------------")

    elif choice == '2':
        _id_number = input("Enter customer ID: ")
        found = None
        for customer in customers:
            if customer._id_number == _id_number:
                found = customer
                break

        if found:
           request = found.returnBike()
           bill, discount, finalbill = shop.returnBike(request)

           print("--- Invoice Display ---")
           print("Customer: {}".format(found._name))
           print("Bike Type: {}".format(found.type_of_bike))
           print("Number of Bikes: {}".format(found.bikes))
           if found.rentalBasis == 1:
               print("Rental Basis: Hourly")
           elif found.rentalBasis == 2:
               print("Rental Basis: Daily")
           elif found.rentalBasis == 3:
               print("Rental Basis: Weekly")
           print("Total Bill Before Any Discounts:${:.2f}".format(bill))
           print("Total Discounts: ${:.2f}".format(discount))
           print("Coupon Used: {}".format(found.coupon if found.coupon else 'None'))
           print("Final Total Bill: ${:.2f}".format(finalbill))
           print("----------------------------")
           print("")

        else:
           print("Customer not found!")

    elif choice == '3':
        shop.displaystock()
        
    elif choice == '4':
        print("End of Day Report: ")
        print("Total Bikes Rented Today: {}".format(shop.daily_bikes_rented))
        print("Total Revenue Today: ${:.2f}".format(shop.daily_revenue))
        print("------------------------------------------------------")
        
    elif choice == '5':
        print("Thank You For Checking Us Out, See You Later!")
        break








# #Test Data for old/current customers

# test1 = Customer()
# test1._name = "Freddy"
# test1._id_number = "10"
# test1.type_of_bike = "mountain"
# test1.bikes = 1
# test1.rentalBasis = 1  # hourly Basis
# test1.rentalTime = datetime.now() - timedelta(hours=4)  # rented 4 hours ago
# test1.coupon = ""


# test2 = Customer()
# test2._name = "Bob"
# test2._id_number = "3"
# test2.type_of_bike = "road"
# test2.bikes = 3
# test2.rentalBasis = 2  # Daily Basis
# test2.rentalTime = datetime.now() - timedelta(days=2)  # rented 2 days 
# test2.coupon = "***BBP"  # valid coupon

# test3 = Customer()
# test3._name = "Carlos"
# test3._id_number = "5"
# test3.type_of_bike = "touring"
# test3.bikes = 6
# test3.rentalBasis = 3  # Weekly Basis
# test3.rentalTime = datetime.now() - timedelta(weeks=1)  # rented 1 week 
# test3.coupon = "" 
