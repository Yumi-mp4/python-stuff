import re

tekst = "Mam 25 lat mieszkam przy ulicy 235"

wynik = re.findall(r"\d+", tekst)

print(wynik)