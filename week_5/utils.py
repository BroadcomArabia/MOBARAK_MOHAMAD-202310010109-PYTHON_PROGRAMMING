def calculate_total(coffee, tea, sandwich):
    return (coffee * 8.5) + (tea * 6.0) + (sandwich * 12.0)


def print_receipt(name, coffee, tea, sandwich, total):
    print("===== RECEIPT =====")
    print("Customer:", name)
    print("Coffee:", coffee)
    print("Tea:", tea)
    print("Sandwich:", sandwich)
    print("-------------------")
    print("Total: RM", total)
    print("===================")