
import pandas as pd
import matplotlib.pyplot as plt

print("\n" + "=" * 50)
print("          PERSONAL SPENDING ANALYSER")
print("=" * 50)

# 1. Load CSV file
try:
    df = pd.read_csv("expenses.csv")
    print("\nExpense data loaded successfully!")

except FileNotFoundError:
    print("\nError: expenses.csv file not found!")
    exit()

# 2. Clean column names
df.columns = df.columns.str.strip().str.lower()

# 3. Clean expense data
df["date"] = pd.to_datetime(df["date"], errors="coerce")

df["amount"] = pd.to_numeric(
    df["amount"].astype(str)
    .str.replace("₹", "", regex=False)
    .str.replace(",", "", regex=False),
    errors="coerce"
)

df["category"] = df["category"].astype("string").str.strip().str.title()

# Remove invalid and duplicate records
df.dropna(subset=["date", "amount", "category"], inplace=True)
df = df[df["amount"] > 0]
df.drop_duplicates(inplace=True)

# 4. Monthly analysis
df["month"] = df["date"].dt.to_period("M")

monthly_expenses = df.groupby("month")["amount"].sum()

# 5. Category analysis
category_expenses = df.groupby("category")["amount"].sum()

# 6. Calculate spending summary
total_spending = df["amount"].sum()
average_spending = monthly_expenses.mean()
highest_month = monthly_expenses.idxmax()

# 7. Display results
print("\n" + "=" * 50)
print("                SPENDING SUMMARY")
print("=" * 50)

print(f"\nTotal Spending: ₹{total_spending:,.2f}")
print(f"Average Monthly Spending: ₹{average_spending:,.2f}")
print(f"Highest Spending Month: {highest_month}")

print("\nMonthly Expenses:")
print(monthly_expenses)

print("\nCategory-wise Expenses:")
print(category_expenses)

# 8. Save cleaned dataset
df.to_csv("cleaned_expenses.csv", index=False)

# 9. Monthly spending chart
plt.figure(figsize=(10, 5))

monthly_expenses.index = monthly_expenses.index.astype(str)

monthly_expenses.plot(
    kind="bar",
    edgecolor="black"
)

plt.title("Monthly Spending Analysis")
plt.xlabel("Month")
plt.ylabel("Expenses (₹)")
plt.xticks(rotation=45)
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()

plt.savefig("monthly_spending.png")
plt.show()

# 10. Category-wise spending chart
plt.figure(figsize=(8, 6))

category_expenses.plot(
    kind="pie",
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Category-wise Spending Analysis")
plt.ylabel("")
plt.tight_layout()

plt.savefig("category_spending.png")
plt.show()

# 11. Generate spending report
with open("spending_summary.txt", "w", encoding="utf-8") as file:

    file.write("PERSONAL SPENDING REPORT\n")
    file.write("=" * 35 + "\n")

    file.write(f"Total Spending: ₹{total_spending:,.2f}\n")
    file.write(f"Average Monthly Spending: ₹{average_spending:,.2f}\n")
    file.write(f"Highest Spending Month: {highest_month}\n")

    file.write("\nMonthly Expenses:\n")
    file.write(monthly_expenses.to_string())

    file.write("\n\nCategory-wise Expenses:\n")
    file.write(category_expenses.to_string())

print("\n" + "=" * 50)
print("       ANALYSIS COMPLETED SUCCESSFULLY!")
print("=" * 50)

print("\nGenerated Files:")
print("1. cleaned_expenses.csv")
print("2. monthly_spending.png")
print("3. category_spending.png")
print("4. spending_summary.txt")
