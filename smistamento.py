"""Smistamento vocale semplice: classifica frasi in diario/spese/appuntamenti/pasti/idee."""
import re, sys
REGOLE = {
 "spese": r"\b(euro|speso|pagato|comprato|incassato)\b",
 "appuntamenti": r"\b(domani|alle \d)\b",
 "pasti": r"\b(mangiato|colazione|pranzo|cena|shake|proteine)\b",
 "idee": r"\b(idea|app|progetto|business)\b",
}
def smista(testo):
    basso = testo.lower()
    for categoria, pattern in REGOLE.items():
        if re.search(pattern, basso):
            return categoria
    return "diario"
if __name__ == "__main__":
    print(smista(" ".join(sys.argv[1:]) or input("Frase: ")))
