import csv
import sys

try:
    with open("data.csv", "r") as f:
        data = csv.reader(f)
        for row in data:
            print(row)
except:
    print("Error: while opening the file")
    sys.exit()

while(1):
    try:
        prompt = int(input("Enter the mileage to estime : "))
        print("Mileage entered is : ", prompt)
    except ValueError:
        print("Error: Please enter a valid mileage")
    except KeyboardInterrupt:
        print("\nProgram interrupted by user")
        break