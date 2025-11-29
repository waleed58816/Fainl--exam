Products = [
["Keto chocol", 20],
["Keto bread"  ,   25],
["Keto juice" ,    10],
["Keto snack"   ,  30],
["Keto coffee"  ,  9,]
]

print("Product List:")
for i, item in enumerate(Products, start=1):
    print(f"{i}- {item[0]} - Price: {item[1]} SAR")

choice = input("\nEnter product number: ")

if choice.isdigit():
    choice = int(choice)

if 1 <= choice <= len(Products):
        name = Products[choice - 1][0]
        price = Products[choice - 1][1]

        total = price + (price * 0.15)

        print(f"\nProduct: {name}")
        print(f"Price before tax: {price} SAR")
        print(f"Price with tax (15%): {total:.2f} SAR")


else:
    print("Error: Please enter numbers only.")


