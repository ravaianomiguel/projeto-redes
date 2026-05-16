import os, json
files = os.listdir("../backups/brasil_holanda/metadata/barl001")
for file in files:
  nf = open("result.html", "a")
  df = open("../backups/brasil_holanda/metadata/barl001/"+file, "r")
  data = json.load(df)
  res = f"<h1>sender: {data["meta"]["sender"]} from {data["meta"]["senderLoc"]} <br> recipient: {data["meta"]["recipient"]} from {data["meta"]["recipientLoc"]} <br> date: {data["meta"]["date"]} language: {data["meta"]["language"]}</h1> {data["text"]}"
  nf.write(res)