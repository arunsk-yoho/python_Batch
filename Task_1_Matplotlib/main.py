import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("employees.csv")

print("Employee data loaded successfully!")

# 1. Bar Chart
avg_salary = df.groupby("department")["salary"].mean()

plt.figure(figsize=(8, 5))
bars = plt.bar(avg_salary.index, avg_salary.values)
plt.bar_label(bars)
plt.title("Average Salary per Department")
plt.xlabel("Department")
plt.ylabel("Average Salary")
plt.tight_layout()
plt.savefig("average_salary.png")
plt.close()

# 2. Histogram
plt.figure(figsize=(8, 5))
plt.hist(df["salary"], bins=5, edgecolor="black")
plt.title("Salary Distribution")
plt.xlabel("Salary")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig("salary_histogram.png")
plt.close()

# 3. Scatter Plot
plt.figure(figsize=(8, 5))
for department in df["department"].unique():
    data = df[df["department"] == department]
    plt.scatter(data["id"], data["salary"], label=department)

plt.title("Employee ID vs Salary")
plt.xlabel("Employee ID")
plt.ylabel("Salary")
plt.legend()
plt.tight_layout()
plt.savefig("employee_scatter.png")
plt.close()

# 4. Line Chart
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
sales = [12, 15, 14, 18, 22, 25]

plt.figure(figsize=(8, 5))
plt.plot(months, sales, marker="o")
plt.title("Monthly Sales")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("monthly_sales.png")
plt.close()

print("All 4 charts created successfully!")