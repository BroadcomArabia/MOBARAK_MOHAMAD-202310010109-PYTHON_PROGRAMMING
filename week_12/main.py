from check import check_computers
from display import count_available
from display import display_status

while True:

    computers = check_computers()

    available = count_available(computers)

    display_status(computers, available)

    again = input("Perform another monitoring cycle? (Y/N): ").upA

    if again != "Y":
        print("Program End.")
        break