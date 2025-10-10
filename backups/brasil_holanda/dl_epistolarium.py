import requests, os, json
rows = os.listdir('htmls')
files = []
for folder in rows:
    for file in os.listdir(f"htmls/{folder}"):
        files.append(f"{folder}/{file.replace(".html","")}")
