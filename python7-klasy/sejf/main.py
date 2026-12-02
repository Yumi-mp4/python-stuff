from MySafe import MySafe
import time

pin = input("Podaj pin: ")
safe = MySafe(pin)

while True:
    print("===== MY SAFE =====")
    print("1.   Otwórz sejf")
    print("2.   Zamknij sejf")
    print("3.   Dodaj przedmiot")
    print("4.   Wyjmij przedmiot")
    print("5.   Pokaż zawartość")
    print("0.   Zakończ program")
    print("===================")

    choice = input("Wybierz opcję: ")
    if choice == "1":
        pin = input("Podaj pin: ")
        if safe.open(pin):
            print("Sejf otwarty.")
        else:
            print("Zły pin!")
    elif choice == "2":
        safe.close()
        print("Sejf zamknięty.")
    elif choice == "3":
        safe.add_item()
    elif choice == "4":
        safe.remove_item()
    elif choice == "5":
        safe.list_items()
    elif choice == "0":
        break
    else:
        print("Niepoprawna opcja!")
    time.sleep(2)