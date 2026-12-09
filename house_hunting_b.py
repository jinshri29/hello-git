annual_salary = float(input("Annual salary (₹): "))
portion_saved = float(input("Portion saved (e.g. 0.30): "))
total_cost = float(input("Flat cost (₹): "))
semi_annual_raise = float(input("Raise every 6 months (e.g. 0.05): "))
portion_down_payment = 0.20     # banks lend 80%; you pay 20% up front
annual_return = 0.07            # savings earn 7% a year

down_payment = portion_down_payment * total_cost
savings = 0
months = 0
while savings < down_payment:
    savings += savings * annual_return / 12
    savings += annual_salary / 12 * portion_saved
    months += 1
    if months % 6 == 0:
        annual_salary *= 1 + semi_annual_raise

print(f"Down payment: ₹{down_payment:,.0f}")
print(f"Number of months: {months} (about {months / 12:.1f} years)")
