def select_from_list(prompt, items):
    while True:
        try:
            choise = int(input(prompt)) - 1
            if 0 <= choise < len(items):
                return items[choise]
            else:
                print("Invalid option")
                continue
        except ValueError:
            print("Invalid option")