import re

kodpocztowy = input("Podaj kod pocztowy: ")

if re.fullmatch(r"\d{2}-\d{3}", kodpocztowy):
    print("kod poprawny")
else:
    print("kod bledny")