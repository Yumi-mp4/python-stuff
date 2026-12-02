class MySafe:
    def __init__(self, pin):
        self.pin = pin
        self.is_open = False
        self.items = []
    def open(self, pin):
        if pin == self.pin:
            self.is_open = True
            return True
        return False
    def close(self ):
        self.is_open = False
    def add_item(self):
        if self.is_open:
            item = input("Podaj przedmiot do dodania: ")
            self.items.append(item)
            print(f"Dodano: {item}")
        else:
            print("sejf zamknięty!")
    def list_items(self):
        if self.is_open:
            if self.items:
                print("Zawartość: ")
                for item in self.items:
                    print(item)
            else:
                print("Sejf pusty!")
        else:
            print("sejf zamknięty!")
    def remove_item(self):
        if self.is_open:
            item = input("podaj przedmiot do wyjęcia: ")
            if item in self.items:
                self.items.remove(item)
                print(f"usunięto {item} z sejfu.")
            else:
                print(f"nie znaleziono przedmiotu {item} w sejfie!")
        else:
            print("Sejf zamknięty!")