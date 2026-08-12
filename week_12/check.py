def check_computers():
    computers = []

    # iterate & check for 5 computers
    for i in range(5):
        status = input("Computer {} Status (A/U/M): ".format(i + 1)).upper()
        computers.append(status)

    return computers