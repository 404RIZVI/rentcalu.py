rent = int(input("Enter your monthly rent:"))
food = int(input("Enter your monthly food expenses:"))
charge_per_unit = float(input("Enter the charge per unit of electricity:"))
elctricity_spent = int(input("Enter your monthly electricity expenses:"))
persons = int(input("Eneter the number of persons living in the room/flat:"))

total_expenses =  (charge_per_unit * elctricity_spent)

output = (food +  rent + total_expenses) // persons

print("Total expenses for the month is", total_expenses)
print("Each persons will be pay",output)


