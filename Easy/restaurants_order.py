
                      #################### Restaurant Capston Project ###########################

import time

class restaurant:

    def __init__(self):
        self.Menu = {'Dal': 100, 
                     'Rice': 150, 
                     '2_Chapati': 20, 
                     'Salad': 50, 
                     'Chaas': 70, 
                     'Sweet': 100}
        
    def display(self):
        print("Welcome to our restaurant")
        for key,value in self.Menu.items(): 
            print(f"{key}: {value}")

    def user(self):

        self.user_order = []  

        for i in range(100):
            items = input("Enter your order from the menu list: ")

            if items in self.Menu:  
                self.user_order.append(items)  
                print("Item Added")
            else:
                print("Item is not present in the Menu list")

            if items.lower() == 'exit':
                break

    def user_order_list(self):
        for i in self.user_order:
            print(f"Order_list: {i}")

        time.sleep(2)
        print("Your order is prepairing")

        time.sleep(2)
        print("Your order is prepared and will be delivered soon on your table")

    def total(self):
        self.sum = 0
        for i in self.user_order:
            print(f"{i}: {self.Menu[i]}")
            self.sum += self.Menu[i]
        print(f"total_amount: {self.sum}")

    def per_person(self):
        self.total_person = 5
        amount_per_person = self.sum / self.total_person
        print(f"Per person: {amount_per_person}")

food = restaurant()
food.display()
food.user()
food.user_order_list()
food.total()
food.per_person()


