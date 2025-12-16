import pandas as pd
import matplotlib.pyplot as plt

# Create dataset based on given sample
data = {
    "ID": [1, 2, 3, 4, 5, 6],
    "Airline": ["SpiceJet", "AirAsia", "Vistara", "Vistara", "Vistara", "Vistara"],
    "Flight": ["SG-8157", "I5-764", "UK-995", "UK-963", "UK-945", "UK-927"],
    "Source": ["Delhi", "Delhi", "Delhi", "Delhi", "Delhi", "Delhi"],
    "Departure_Time": ["Early_Morning", "Early_Morning", "Morning", "Morning", "Morning", "Morning"],
    "Stops": ["zero", "zero", "zero", "zero", "zero", "zero"],
    "Arrival_Time": ["Morning", "Early_Morning", "Afternoon", "Morning", "Afternoon", "Morning"],
    "Destination": ["Mumbai", "Mumbai", "Mumbai", "Mumbai", "Mumbai", "Mumbai"],
    "Class": ["Economy", "Economy", "Economy", "Economy", "Economy", "Economy"],
    "Duration_hr": [2.33, 2.17, 2.25, 2.33, 2.33, 2.08],
    "Days_Left": [1, 1, 1, 1, 1, 1],
    "Price": [5953, 5956, 5955, 5955, 5955, 6060]
}

# Load DataFrame
df = pd.DataFrame(data)

# Display dataset
print("\nDataset:")
print(df)

# -------------------------------
# Average price by airline
# -------------------------------
avg_price = df.groupby("Airline")["Price"].mean()
print("\nAverage Ticket Price by Airline:")
print(avg_price)

avg_price.plot(kind="bar")
plt.xlabel("Airline")
plt.ylabel("Average Price (INR)")
plt.title("Average Airline Ticket Price")
plt.show()

# -------------------------------
# Ticket price vs duration
# -------------------------------
plt.scatter(df["Duration_hr"], df["Price"])
plt.xlabel("Flight Duration (Hours)")
plt.ylabel("Ticket Price (INR)")
plt.title("Ticket Price vs Flight Duration")
plt.show()

# -------------------------------
# Ticket price by arrival time
# -------------------------------
arrival_price = df.groupby("Arrival_Time")["Price"].mean()
print("\nAverage Price by Arrival Time:")
print(arrival_price)

arrival_price.plot(kind="bar")
plt.xlabel("Arrival Time")
plt.ylabel("Average Price (INR)")
plt.title("Ticket Price by Arrival Time")
plt.show()

# -------------------------------
# Cheapest and Costliest Flights
# -------------------------------
print("\nCheapest Flight:")
print(df.loc[df["Price"].idxmin()])

print("\nCostliest Flight:")
print(df.loc[df["Price"].idxmax()])
import pandas as pd
import matplotlib.pyplot as plt

# Create dataset based on given sample
data = {
    "ID": [1, 2, 3, 4, 5, 6],
    "Airline": ["SpiceJet", "AirAsia", "Vistara", "Vistara", "Vistara", "Vistara"],
    "Flight": ["SG-8157", "I5-764", "UK-995", "UK-963", "UK-945", "UK-927"],
    "Source": ["Delhi", "Delhi", "Delhi", "Delhi", "Delhi", "Delhi"],
    "Departure_Time": ["Early_Morning", "Early_Morning", "Morning", "Morning", "Morning", "Morning"],
    "Stops": ["zero", "zero", "zero", "zero", "zero", "zero"],
    "Arrival_Time": ["Morning", "Early_Morning", "Afternoon", "Morning", "Afternoon", "Morning"],
    "Destination": ["Mumbai", "Mumbai", "Mumbai", "Mumbai", "Mumbai", "Mumbai"],
    "Class": ["Economy", "Economy", "Economy", "Economy", "Economy", "Economy"],
    "Duration_hr": [2.33, 2.17, 2.25, 2.33, 2.33, 2.08],
    "Days_Left": [1, 1, 1, 1, 1, 1],
    "Price": [5953, 5956, 5955, 5955, 5955, 6060]
}

# Load DataFrame
df = pd.DataFrame(data)

# Display dataset
print("\nDataset:")
print(df)

# -------------------------------
# Average price by airline
# -------------------------------
avg_price = df.groupby("Airline")["Price"].mean()
print("\nAverage Ticket Price by Airline:")
print(avg_price)

avg_price.plot(kind="bar")
plt.xlabel("Airline")
plt.ylabel("Average Price (INR)")
plt.title("Average Airline Ticket Price")
plt.show()

# -------------------------------
# Ticket price vs duration
# -------------------------------
plt.scatter(df["Duration_hr"], df["Price"])
plt.xlabel("Flight Duration (Hours)")
plt.ylabel("Ticket Price (INR)")
plt.title("Ticket Price vs Flight Duration")
plt.show()

# -------------------------------
# Ticket price by arrival time
# -------------------------------
arrival_price = df.groupby("Arrival_Time")["Price"].mean()
print("\nAverage Price by Arrival Time:")
print(arrival_price)

arrival_price.plot(kind="bar")
plt.xlabel("Arrival Time")
plt.ylabel("Average Price (INR)")
plt.title("Ticket Price by Arrival Time")
plt.show()

# -------------------------------
# Cheapest and Costliest Flights
# -------------------------------
print("\nCheapest Flight:")
print(df.loc[df["Price"].idxmin()])

print("\nCostliest Flight:")
print(df.loc[df["Price"].idxmax()])
