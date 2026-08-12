def count_available(computers):
    available = 0

    for status in computers:
        if status == "A":
            available += 1

    return available

def display_status(computers, available):
    print("\n========== LAB STATUS ==========")

    for number in range(len(computers)):
        print("Computer {} : {}".format(number + 1, computers[number]))

    print("--------------------------------")
    print("Available Computers :", available)
    print("================================")