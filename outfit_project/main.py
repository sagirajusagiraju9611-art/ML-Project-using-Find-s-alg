import csv

# ✅ Read data (VERY IMPORTANT — don't delete this)
data = []
with open('data.csv', 'r') as file:
    reader = csv.reader(file)
    next(reader)  # skip header
    for row in reader:
        data.append(row)

# ✅ Initialize hypothesis
hypothesis = ['0'] * (len(data[0]) - 1)

# ✅ Apply Find-S
for row in data:
    for i in range(len(hypothesis)):
        if hypothesis[i] == '0':
            hypothesis[i] = row[i]
        elif hypothesis[i] != row[i]:
            hypothesis[i] = '?'

print("\nFinal Hypothesis:", hypothesis)

# ✅ Manual input
print("\nEnter your details:")

location = input("Location: ")
weather = input("Weather (Sunny/Rainy/Cloudy): ")
temp = input("Temperature (Hot/Cold): ")
occasion = input("Occasion (Casual/Formal): ")

user = [location, weather, temp, occasion]

print("\nInput:", user)

# ✅ Matching logic
found = False

for row in data:
    if row[0] == user[0] and row[1] == user[1] and row[2] == user[2] and row[3] == user[3]:
        print("Suggested Outfit:", row[4])
        found = True
        break

if not found:
    print("Suggested Outfit: Not found in dataset")