name = input("Enter customer name: ")

total = 0
count = 0

while True:
    product = input("Enter product name (or 'done' to finish): ")
    
    if product == "done":
        break
    
    price = float(input("Enter price: "))
    
    total += price
    count += 1

print("Customer :", name.upper())
print("Items :", count)
print("Subtotal :", total, "KZT")
