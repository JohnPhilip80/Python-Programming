import matplotlib.pyplot as plt

departments = ["IT", "HR", "Finance"]
salaries = [60000,7000,50000]

plt.bar(departments,salaries, color=["blue","red","green"],width=0.5)
plt.title("Average Salaries by Department")
plt.xlabel("Department")
plt.ylabel("Average Salaries")
plt.show()