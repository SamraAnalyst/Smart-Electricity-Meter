# Smart Electricity Meter - Python Challenge
# Logic: Calculating weekly usage, finding the free day, and predicting the bill.

print("┌──────────────────────────────────┐")
print("│     Smart Electricity Meter      │")
print("└──────────────────────────────────┘")
print("")

# Step 1: User se har din ka data lena (input as a float for decimal values)
monday = float(input("How many kWh did you use on Monday? "))
tuesday = float(input("How many kWh did you use on Tuesday? "))
wednesday = float(input("How many kWh did you use on Wednesday? "))
thursday = float(input("How many kWh did you use on Thursday? "))
friday = float(input("How many kWh did you use on Friday? "))
saturday = float(input("How many kWh did you use on Saturday? "))
sunday = float(input("How many kWh did you use on Sunday? "))

# Step 2: Calculate The Total Units (By adding all days)
total_units = monday + tuesday + wednesday + thursday + friday + saturday + sunday

# Step 3: Convert Data Into List Then Find min() easily
usage_list = [monday, tuesday, wednesday, thursday, friday, saturday, sunday]
days_list = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]

# Step 4: Calculate lowest units
lowest_units = min(usage_list)

# Step 5: Calculate Free day (By using index)
lowest_day_index = usage_list.index(lowest_units)
lowest_day_name = days_list[lowest_day_index]

# Step 6: Calculate Chargeable units  (By Subtract free days)
chargeable_units = total_units - lowest_units

# Step 7: calculate Bills(Rate: £0.25 per kWh)
total_bill = total_units * 0.25
final_bill = chargeable_units * 0.25

# Step 8:Print Final Summary  (Using f-strings)
print(f"Lowest_Units {lowest_units}")
print(f"Lowest Units: {lowest_units} kWh on {lowest_day_name}")
print(f"Chargeable_Units {chargeable_units}")
print(f"Total Bill {total_bill}")
print(f"Final Bill: £{final_bill:.2f}")


