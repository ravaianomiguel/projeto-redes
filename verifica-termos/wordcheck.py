import requests, sys
filename = sys.argv[1]      
def gen_query(term):
    query = "q=++%2Bdate_lo%3A%5B1620-01-01T00%3A00%3A00Z+TO+*%5D+%2Bdate_hi%3A%5B*+TO+1650-12-31T23%3A59%3A59Z%5D+%2Btext%3A("
    with open(filename, "r", encoding="utf-8") as file:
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
while True:
    term = input("palavra a tentar: ")
    if term == "exit": break
    if term.split()[0] == "save":
        nt = term.split()[1]
        url = ""
        ext = "json"
        if nt == "csv": 
            url = f"https://tc13.huygens.knaw.nl/glp-ckcc/search/{key}?rows={num}&csv=true"
            ext = "csv"
        elif nt == "geo": url = f"https://tc13.huygens.knaw.nl/glp-ckcc/places/graph/{key}?json=true"
        elif nt == "rede": url = f"https://tc13.huygens.knaw.nl/glp-ckcc/persons/graph/{key}?json=true"
        elif nt == "cocitation": url = f"https://tc13.huygens.knaw.nl/glp-ckcc/persons/graph/{key}?json=true"
        cont = requests.get(url)._content
        with open(f"{nt}.{ext}", "w", encoding="utf-8") as file:
            file.write(cont.decode("utf-8"))
        continue
    res = requests.post("https://tc13.huygens.knaw.nl/glp-ckcc/search", data=gen_query(term)).json()
    new = res['numFound']
    key = res['key']
    print(f"Número de cartas encontradas: {new}")
    if new > num:
        with open(filename, "a", encoding="utf-8") as file:
            file.write("\n"+term)
        print(f"Termo adicionou {new - num} cartas ao total, salvo no arquivo")
        num = new
    else:
        print("Não foram encontradas novas cartas, o termo não foi salvo.")