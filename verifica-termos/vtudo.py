import requests, sys
filename = sys.argv[1]
file_new = sys.argv[2]      
def gen_query(term):
    query = "q=++%2Bdate_lo%3A%5B1620-01-01T00%3A00%3A00Z+TO+*%5D+%2Bdate_hi%3A%5B*+TO+1650-12-31T23%3A59%3A59Z%5D+%2Btext%3A("
    with open(file_new, "r", encoding="utf-8") as file:
        txt = file.read()
        txt = txt.split("\n")
        for line in txt:
            line = line.replace('"', "%22" )
            query+= line.replace(" ", "+" ) + "+"
    term = term.replace('"', "%22")
    query+= term.replace(" ", "+" )
    query += ")&sort=date"
    return query

res = requests.post("https://tc13.huygens.knaw.nl/glp-ckcc/search", data=gen_query("")).json()
num = res['numFound']
print(f"Número de cartas: {num}")
key = res['key']
with open(filename, "r", encoding="utf-8") as file:
    txt = file.read()
    txt = txt.split("\n")
    for term in txt:
        res = requests.post("https://tc13.huygens.knaw.nl/glp-ckcc/search", data=gen_query(term)).json()
        new = res['numFound']
        key = res['key']
        print(f"Número de cartas encontradas: {new}")
        if new > num:
            with open(file_new, "a", encoding="utf-8") as file:
                file.write("\n"+term)
            print(f"Termo adicionou {new - num} cartas ao total, salvo no arquivo")
            num = new
        else:
            print("Não foram encontradas novas cartas, o termo não foi salvo.")