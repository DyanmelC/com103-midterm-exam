student_name = input("Please enter name: ")
while student_name == "":
    print("Invalid")
    student_name = input("Please enter name: ")

weekly_budget = input("Please enter weekly budget: ")
while weekly_budget == "" or not weekly_budget.isdigit():
    print("Invalid")
    weekly_budget = input("Please enter weekly budget: ")

weekly_budget = float(weekly_budget)

print("Hello, " + student_name)
print("Your weekly budget is: P" + str(weekly_budget))
