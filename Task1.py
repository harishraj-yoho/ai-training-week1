import pandas as pd
import matplotlib.pyplot as plt

df=pd.read_csv("employees.csv")

print(df)

##Bar chart average salary

avg_salary=df.groupby("department")["salary"].mean()

plt.figure(figsize=(8,5))

bars=plt.bar(avg_salary.index,avg_salary.values,color="skyblue")

plt.title("Average Salary per Department")
plt.xlabel("Department")
plt.ylabel("Average Salary")

plt.bar_label(bars, fmt="%.0f")

plt.tight_layout()
plt.savefig("bar_chart.png")
plt.show()

##histogram of salaires

plt.figure(figsize=(8,5))

plt.hist(df["salary"],bins=5,color="orange",edgecolor="black")

plt.title("Salary Distribution")
plt.xlabel("salary")
plt.ylabel("frequency")

plt.tight_layout()
plt.savefig("histogram.png")
plt.show()

##scatter plot

plt.figure(figsize=(8,5))

for department in df["department"].unique():
    dept_data = df[df["department"]==department]
    plt.scatter(
        dept_data["id"],
        dept_data["salary"],
        label=department
    )

plt.title("Employee ID vs Salary by department")
plt.xlabel("Employee ID")
plt.ylabel("Salary")

plt.legend(title="Department")

plt.tight_layout()
plt.savefig("scatter_plot.png")
plt.show()

##Line chart

months =["Jan","Feb","Mar","Apr","May","Jun"]
sales =[12,15,14,18,22,25]

plt.figure(figsize=(8,5))

plt.plot(months,sales,marker="o",linestyle="-")

plt.title("Month sales")
plt.xlabel("Month")
plt.ylabel("Sales")

plt.tight_layout()
plt.savefig("line_chart.png")
plt.show()

##Bonus Challenge

fig, ax=plt.subplots(2,2,figsize=(12,8))

ax[0,0].bar(avg_salary.index,avg_salary.values,color="skyblue")
ax[0,0].set_title("Average Salary per Department")
ax[0,0].set_xlabel("Department")
ax[0,0].set_ylabel("Salary")

ax[0,1].hist(df["salary"],bins=5,color="orange",edgecolor="black")
ax[0,1].set_title("Salary Distribution")
ax[0,1].set_xlabel("Salary")
ax[0,1].set_ylabel("frequency")

for department in df["department"].unique():
    dept_data=df[df["department"]==department]
    ax[1,0].scatter(dept_data["id"],dept_data["salary"],label=department)

ax[1,0].set_title("ID vs Salary")
ax[1,0].set_xlabel("ID")
ax[1,0].set_ylabel("Salary")
ax[1,0].legend()

ax[1,1].plot(months,sales,marker="o")
ax[1,1].set_title("Monthly sales")
ax[1,1].set_xlabel("Months")
ax[1,1].set_ylabel("Sales")

plt.tight_layout()

plt.savefig("all_charts.png")

plt.show()