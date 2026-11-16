import re

tekst = input("podaj tekst: ")

if re.fullmatch(r"(?=\S+)(?=.{10,})[A-Z]{2}\d{3,}\W.*[a-z]", tekst):
    print("poprawny")

else:
    print("niepoprawny")