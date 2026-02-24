#Pranav Kumar Tyagi
#Roll No-202501100700106
#ECE-B

total = 0
discount = 0

item_count = int(input("Enter number of unique items: "))  # item count

for i in range(1, item_count + 1):
    print(f"\nItem {i}")
    
    item_quantity = int(input(f"Enter quantity of item {i}: "))  # quantity input
    price = float(input(f"Enter price of item {i}: "))  # price input
    
    total += price * item_quantity  # add to total

# Apply 10% discount if total exceeds Rs. 100
if total > 100:
    discount = 10
    new_total = total - (0.10 * total)
else:
    new_total = total

print("\n----- BILL SUMMARY -----")
print("Total before discount:", total, "Rs")
print("Discount applied:", discount, "%")
print("Total after discount:", new_total, "Rs")
print("Total saving:", total - new_total, "Rs")