target_yes = 0
target_no = 0
total_sales = 0

number_of_items = int(input("Enter number of food items: "))

for i in range (number_of_items):
    sales_for_items = int(input(f"Enter sales for Item {i+1}: "))
    total_sales += sales_for_items
    if sales_for_items >= 500:
        target_yes += 1
    else:
        target_no += 1

def calculate_average(total_sales, number_of_items):
    average_sales = total_sales / number_of_items
    return average_sales

def display_report():
    print("CANTEEN SALES REPORT")
    print(f"Average sales: PHP {calculate_average(total_sales, number_of_items):.2f} | Meeting Target: {target_yes} | Below Target: {target_no} ")

calculate_average(total_sales, number_of_items)
display_report()

# CHRIZZIA JILLIAN M. MEDRANO
# 8 - ADELFA
