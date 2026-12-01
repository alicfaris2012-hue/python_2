loyalty_members = {"Alice", "Bob", "Charlie"}
buyer = input("Enter buyer name: ")

if buyer in loyalty_members:
    print("Buyer is a part  of the loyalty program. Extra sales and goods are allowed!")
    else:
        print("Buyer isnt a part of the loyalty program.")