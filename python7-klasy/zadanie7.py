import re

tekst = "mam 22 lata, 156 milionów dolarów długu i ścigają mnie 3 oddziały służb"

print(tekst)
print("======")

trzyliterowe = re.findall(r"\b[a-zA-Z]{3}\b", tekst)
print(trzyliterowe)