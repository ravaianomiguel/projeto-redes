# Verificador de termos

## Uso

```bash
python wordcheck.py query.txt
```

Durante a execução:

* Digite **termos** a testar e pressione **Enter**.
* Use `exit` para encerrar.
* Use `save <tipo>` para exportar os resultados atuais.

Tipos disponíveis para `save`:

* `save csv` — salva os resultados completos em formato CSV.
* `save geo` — exporta dados geográficos (lugares) em JSON.
* `save rede` — exporta o grafo de pessoas em JSON.
* `save cocitation` — exporta o grafo de co-citação em JSON.

Os arquivos são salvos no diretório atual com o nome `<tipo>.<extensão>`.

---

## Exemplo

``` sh
Número de cartas: 148
palavra a tentar: BRASILIAM
Número de cartas encontradas: 182
Termo adicionou 34 cartas ao total, salvo no arquivo
palavra a tentar: "Rio Grande"
Número de cartas encontradas: 183
Termo adicionou 1 cartas ao total, salvo no arquivo
palavra a tentar: save csv
palavra a tentar: save geo
palavra a tentar: exit
```

---

## Descrição

* Recebe um arquivo `.txt` com termos iniciais de busca.
* Testa novos termos e salva automaticamente os que aumentam o total de cartas encontradas.
* Permite exportar os resultados atuais da busca em diferentes formatos (CSV, JSON, grafos).
