inventory = {
    "Apples": 50,
    "Bananas": 10,
    "Oranges": 0,
    "Milk": 5,
    "Bread": 25
}

restock_lists = {}

for key,value in inventory.items():
    if value > 40:
        restock_lists[key] = "Overstocked"
    elif value >= 21 and value <= 40:
        restock_lists[key] = "Healthy"
    elif value >= 1 and value <= 20:
        restock_lists[key] = "Low Stock"
    elif value == 0:
        restock_lists[key] = "Out of Stock"
print(restock_lists)
#This program is an example to practice
#how we can use dictionaries

#Once the new dictionary is created, we can also
#use functions to make this into an automated process with
#other data.