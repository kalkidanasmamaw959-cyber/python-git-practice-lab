try:
    with open("message.txt", "r") as file:
        data = file.read().upper()
        print(data)

except FileNotFoundError:
    print("Error: message.txt was not found.")