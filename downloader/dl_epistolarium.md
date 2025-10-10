# Baixador ePistolarium
## Requisitos
Para rodar o script é necessário Python e a bibilioteca requests.
Após instalar o Python, a biblioteca pode ser instalada com o `pip`:
``` bash
$ pip install requests
```
## Baixar o script
para baixar o arquivo na pasta do terminal, digite:
``` bash
$ curl -o dl_epistolarium.py https://gist.githubusercontent.com/ravaianomiguel/1713411b8cac0e8a970d6fde23a72907/raw/5a5a6ed692d20b697d892a6d6e06390e44e5df37/dl_epistolarium.py
```
ou salve o arquivo clicando [aqui](https://gist.githubusercontent.com/ravaianomiguel/1713411b8cac0e8a970d6fde23a72907/raw/5a5a6ed692d20b697d892a6d6e06390e44e5df37/dl_epistolarium.py).
## Coletando os dados de pesquisa
Faça a query e baixe o csv como indicado abaixo:
<img width="1184" height="506" alt="OnPaste 20250909-212435" src="https://gist.github.com/user-attachments/assets/18d6eace-216e-4a81-a566-ea7f771a67b7" />
## Utilizando o script
Para baixar as cartas, basta rodar o comando e especificar a localização do csv baixado:
``` bash
$ python dl_epistolarium.py exemplo.csv
```
### Observações:
- Você pode arrastar o arquivo até o terminal que o caminho dele já vai ser especificado
- A sessão do terminal deve estar na mesma pasta que o script, senão o caminho dele também deve ser especificado
- Esse script **Não** baixa o JSON do grafo, porém é possível construir ele a partir do CSV 😉
### Lidando com erros
Podem acontecer erros de comunicação entre o script e o servidor do ePistolarium, quando isso acontece, o programa para. Porém você pode retomar o progresso com `-c`, basta ver a posicão da carta quando ocorreu o erro:
```bash
$ python dl_epistolarium.py dados.csv
0/6 baixando groo001/1757
1/6 baixando groo001/1761
2/6 baixando groo001/1966
3/6 baixando huyg001/4694
*erro*
$ python dl_epistolarium.py dados.csv -c 3
3/6 baixando huyg001/4694
4/6 baixando huyg001/4806
5/6 baixando huyg003/1860
sucesso!
```
Nesse exemplo o erro ocorreu na carta 3/6, então se adicionou `-c 3` ao comando.
### Saída
O script vai mostrar uma saída como essa:
```
0/6 baixando groo001/1757
1/6 baixando groo001/1761
2/6 baixando groo001/1966
3/6 baixando huyg001/4694
4/6 baixando huyg001/4806
5/6 baixando huyg003/1860
sucesso!
```
O script vai criar duas pastas:
- `text`: contém os htmls das cartas
- `metadata`: contém os metadados das cartas
você pode baixar apenas uma dessas pastas com a opção `-f FORMATO`, que pode ser `html` ou `json`, por exemplo:
```bash
 $ python dl_epistolarium.py exemplo.csv -f html
```
baixa apenas a pasta `text`
### Exemplo de saída das pastas
```
./
├─dados.csv*
├─metadata/
│ ├─groo001/
│ │ ├─1757.json
│ │ ├─1761.json
│ │ └─1966.json
│ ├─huyg001/
│ │ ├─4694.json
│ │ └─4806.json
│ └─huyg003/
│   └─1860.json
└─text/
  ├─groo001/
  │ ├─1757.html
  │ ├─1761.html
  │ └─1966.html
  ├─huyg001/
  │ ├─4694.html
  │ └─4806.html
  └─huyg003/
    └─1860.html
```
#### Exemplo para a carta `huyg003/1860`
json dela:
``` json
{
    "meta": {
        "sender": "Oldenburg, Henry (1619-1677)",
        "recipient": "Huygens, Christiaan (1629-1695)",
        "appendixOf": null,
        "extraFields": [],
        "appendices": [
            "huyg003/1861"
        ],
        "pid": "huyg003/1860",
        "senderLoc": "London (gb)",
        "recipientLoc": "Paris (fr)",
        "extra": {},
        "date": "1672-01-25",
        "language": "French"
    },
    "pid": "huyg003/1860",
    "keywords": {
        "words": [
            "justel",
            "description",
            "trouuer",
            "janvier",
            "monstrer",
            "exemplaire",
            "figure",
            "autheur",
            "entendre"
        ]
    },
    "simLetters": {},
    "text": "\n<div class=\"letter\">\n<div class=\"opener\">\n<p lang=\"?\" n=\"p1\" r=\"1.000\">A londres le 15 janvier 1672.</p>\n<p lang=\"?\" n=\"p2\" r=\"1.000\">Monsieur,</p>\n</div>\n<p lang=\"fr\" n=\"p3\" r=\"1.461\">Voicy l'effect de la promesse, que ie vous fis par ma derniere du 1 janvier. vous verrez par la description et la figure ce que c'est, plus particulierement que ce que ie vous en dis grossierement dans la dite lettre. Vous aurez la bont\u00e9 de nous en dire vostre opinion. Il y aura quelque difficult\u00e9 de trouuer vne substance refleschissante, qui se puisse conserver nette. De mesme, il ne sera pas si facile, de trouuer les objects par cete sorte de Telescopes. On croit pourtant, que l'on pourra trouuer quelque expedient pour l'un et l'autre.</p>\n<p lang=\"fr\" n=\"p4\" r=\"1.591\">Je croy, Monsieur, que vous aurez v\u00fb la Description imprim\u00e9e de la trompe de Monsieur <span class=\"upername\">Moreland</span>. j'auois pri\u00e9 Monsieur <span class=\"rpername\" title=\"Vernon, Francis (1637-1676)\">Vernon</span> de vous la faire voir, et de vous demander vos pensees sur le Probleme, que l'Autheur y a inser\u00e9, touchant la veritable figure, et les dimensions d'un Instrument, qui aggrandit le plus et le mieux la voix de l'homme.</p>\n<p lang=\"fr\" n=\"p5\" r=\"1.479\">J'ay envoy\u00e9 au mesme les Transactions du mois de Decembre, qu'il ne manquera pas de vous monstrer s'il vous plait de prendre la peine de les lire. Je ne manquerois pas de vous en envoyer vn Exemplaire toutes les fois, qu'on en imprime, si ie croiois, qu'elles fussent dignes de vous, et que le pacquet n'en fut trop enfl\u00e9.</p>\n<p lang=\"fr\" n=\"p6\" r=\"1.532\">Monsieur le Chevalier <span class=\"rpername\" title=\"Moray, Robert (1610-1673)\">Moray</span> vous fait ses humbles baisemains, et tous vous autres amis icy seront tres aises d'entendre la continuation de vostre sant\u00e9, si importante au progres des sciences solides. Je vous baise les mains et suis</p>\n<div class=\"closer\">\n<p lang=\"fr\" n=\"p7\" r=\"1.501\">Monsieur\n<br/>Vostre tres humble et tres obeissant seruiteur <span class=\"rpername\" title=\"Oldenburg, Henry (1619-1677)\">H. Oldenburg</span>.</p>\n</div>\n<p lang=\"fr\" n=\"p8\" r=\"1.325\">Si Monsieur <span class=\"rpername\" title=\"Justel, Henri (1620-1693)\">Justel</span> desire de voir, et mesme de faire copier la figure et la description de ce telescope de Monsieur <span class=\"rpername\" title=\"Newton, Isaac (1643-1727)\">Newton</span>, ie vous prie de luy en faire part.\n<div class=\"figure\"><img alt=\"[huyg003oeuv07ill21.gif]\" src=\"http://tiler01.huygensinstituut.knaw.nl/ckcc/huyg003oeuv/huyg003oeuv07ill21.gif\"/></div>\nJ'espere que vous avez receu ma lettre du 1 janvier 1672; et ie seray bien aise d'entendre, que celle-cy vous ait est\u00e9 bien rendue.</p>\n<p lang=\"fr\" n=\"p9\" r=\"1.542\">P.S. Je m'estonne Monsieur, que vous n'auez pas encor receu la 3<span class=\"sup\">me</span> partie du livre de Monsieur <span class=\"rpername\" title=\"Wallis, John (1616-1703)\">Wallis</span> de Motu et Mechanice; dont ie vous envoiay, de la part de l'Autheur, vn Exemplaire le 13<span class=\"sup\">me</span> Octobre 1671, par la voye de Monsieur <span class=\"upername\">Rancher</span>, grand amy de Monsieur <span class=\"rpername\" title=\"Justel, Henri (1620-1693)\">Justel</span>; comme ie fis au mesme temps, vn autre \u00e0\nMonsieur <span class=\"rpername\" title=\"Carcavy, Pierre de (1600-1684)\">Carcavy</span>. Je vous prie, d'en vouloir parler \u00e0 Monsieur <span class=\"rpername\" title=\"Justel, Henri (1620-1693)\">Justel</span>, et luy monstrer ce que i'en dis icy. Je suis tres-assur\u00e9 que i'ay fait ce que dessus, l'ayant marqu\u00e9 dans mes tablettes.</p>\n</div>\n<div class=\"para\">\n<p lang=\"fr\" n=\"p10\" r=\"1.429\">A Monsieur Monsieur <span class=\"rpername\" title=\"Huygens, Christiaan (1629-1695)\">Christian Hugens de Zulichem</span> \u00e0 la Bibliotheque du Roy \u00e0 Paris.\n<br/>10 \u03b2</p>\n</div>\n"
}
```
html dela no navegador:
<img width="1189" height="853" alt="image" src="https://gist.github.com/user-attachments/assets/c29796bf-b624-4890-9b72-2be4c9f4ae38" />