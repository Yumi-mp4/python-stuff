import re

numer = input("podaj numer telefonu(oddzielone spacjami): ")

if re.fullmatch(r"\d{3} \d{3} \d{3}", numer):
    print("poprawny")
else:
    print("niepoprawny")