valid_sales = []
total=0

with open("sales.txt","r") as file:
    data=file.readlines()
    for line in data:
            try:
                valid_sales.append(int(line))
                total+=int(line)
            except ValueError:
                continue
    print(f"Total Valid sales is:{total}")
