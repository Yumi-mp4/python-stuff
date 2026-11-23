import re

tekst = "mam 22 lata, 156 milionów dolarów długu i ścigają mnie 3 oddziały służb"

print(tekst)
print("======")

trzycyfrowe = re.findall(r"\b\d{3}\b", tekst)
print(trzycyfrowe)