"""Pipeline contenuti: da lista frasi a piano 7 giorni."""
def piano(frasi):
    giorni = ["lunedi","martedi","mercoledi","giovedi","venerdi","sabato","domenica"]
    return {g: frasi[i % len(frasi)] for i, g in enumerate(giorni)} if frasi else {}
