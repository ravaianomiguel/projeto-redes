import csv, requests, os, json, argparse
parser = argparse.ArgumentParser()
parser.add_argument("-f", "--format")
parser.add_argument("-c", "--continue-from", type=int)
parser.add_argument("filename")
args = parser.parse_args()
rows = []
with open(args.filename, "r") as csvfile:
    x = csv.reader(csvfile, delimiter=";")
    for row in x:
        rows.append(row)
tam = len(rows)
cont = args.continue_from
if cont == None: cont = 0
for ind, row in enumerate(rows):
    if ind < cont : continue
    print(f"{ind}/{tam} baixando {row[0]}")
    letter = requests.get("https://tc13.huygens.knaw.nl/glp-ckcc/letters/"+row[0]+"/text").json()
    if args.format != "json":
        os.makedirs("text/"+row[0].split("/")[0], exist_ok=True)
        with open("text/"+row[0]+".html", 'w',encoding="utf-8") as file:
            file.write(letter["text"])
    if args.format != "html":
        os.makedirs("metadata/"+row[0].split("/")[0], exist_ok=True)
        with open("metadata/"+row[0]+".json", 'w',encoding="utf-8") as file:
            file.write(json.dumps(letter,indent=4))
print("sucesso!")