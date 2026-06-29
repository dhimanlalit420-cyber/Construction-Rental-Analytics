import pandas as pd
import matplotlib.pyplot as plt

customers = pd.read_csv("customers.csv")
equipment = pd.read_csv("equipment.csv")
rentals = pd.read_csv("rentals.csv")
payments = pd.read_csv("payments.csv")

rentals["DateOut"] = pd.to_datetime(rentals["DateOut"])
rentals["DateReturned"] = pd.to_datetime(rentals["DateReturned"])

rentals["Days"] = (rentals["DateReturned"] - rentals["DateOut"]).dt.days + 1

data = rentals.merge(equipment, on="EquipmentID")
data = data.merge(customers, on="CustomerID")

data["RentAmount"] = data["Qty"] * data["DailyRent"] * data["Days"]

print("\nRental Report:")
print(data[["RentalID", "CustomerName", "EquipmentName", "Qty", "Days", "RentAmount"]])

print("\nTotal Revenue:")
print(data["RentAmount"].sum())

print("\nRevenue by Customer:")
customer_revenue = data.groupby("CustomerName")["RentAmount"].sum()
print(customer_revenue)

print("\nRevenue by Equipment:")
equipment_revenue = data.groupby("EquipmentName")["RentAmount"].sum()
print(equipment_revenue)

payments["Balance"] = payments["TotalBill"] - payments["PaidAmount"]

print("\nOutstanding Payments:")
print(payments.merge(customers, on="CustomerID")[["CustomerName", "TotalBill", "PaidAmount", "Balance"]])

customer_revenue.plot(kind="bar")
plt.title("Revenue by Customer")
plt.xlabel("Customer")
plt.ylabel("Revenue")
plt.tight_layout()
plt.savefig("customer_revenue_chart.png")
plt.show()

equipment_revenue.plot(kind="bar")
plt.title("Revenue by Equipment")
plt.xlabel("Equipment")
plt.ylabel("Revenue")
plt.tight_layout()
plt.savefig("equipment_revenue_chart.png")
plt.show()

rented_qty = data.groupby("EquipmentID")["Qty"].sum().reset_index()
inventory = equipment.merge(rented_qty, on="EquipmentID", how="left")
inventory["Qty"] = inventory["Qty"].fillna(0)
inventory["AvailableStock"] = inventory["TotalStock"] - inventory["Qty"]

print("\nInventory Status:")
print(inventory[["EquipmentName", "TotalStock", "Qty", "AvailableStock"]])

inventory.to_csv("inventory_status.csv", index=False)

data.to_csv("rental_report.csv", index=False)

print("\nRental report and charts created successfully.")

with open("project_summary.txt", "w") as file:
    file.write("Construction Rental Analytics System\n\n")
    file.write(f"Total Revenue: {data['RentAmount'].sum()}\n")
    file.write(f"Top Customer: {customer_revenue.idxmax()}\n")
    file.write(f"Top Equipment: {equipment_revenue.idxmax()}\n")

print("\nInventory status and project summary created.")