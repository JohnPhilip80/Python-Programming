principal_amount = 5000
number_of_years = 5
rate_of_interest = 8.5

interest_amount = (principal_amount * number_of_years *
                   rate_of_interest/100)
total_amount = principal_amount + interest_amount

print("Principal amount:",principal_amount)
print("Number of Years:",number_of_years)
print("Rate of Interest:",rate_of_interest)
print("Total Interest :",interest_amount)
print("Total amount after ", number_of_years,
      " Years:",total_amount)