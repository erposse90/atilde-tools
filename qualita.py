"""Controllo qualita testo: segnala ridondanze."""
import re, sys
def controlla(testo):
    parole = re.findall(r"\w+", testo.lower())
    ripetute = [p for p in set(parole) if parole.count(p) > 5 and len(p) > 4]
    return {"parole": len(parole), "ripetute": sorted(ripetute)}
if __name__ == "__main__":
    print(controlla(" ".join(sys.argv[1:])))
