import re

tekst = "abc12443sjfdhk99384h8&^%$_4"

print(re.sub(r"\d", "#", tekst))