# JSON → GEXF Converter

### Conversor de arquivos JSON para o formato GEXF (compatível com Gephi)

Este projeto fornece um script simples e robusto para converter arquivos
JSON contendo redes (nodes + edges) no formato **GEXF**, usado em
ferramentas como **Gephi**, **Cytoscape**, **NetworkX**, entre outras.

------------------------------------------------------------------------

## 📘 Sobre o projeto

O script `json_to_gexf_conv.py` permite:

-   Converter arquivos JSON estruturados como:

    ``` json
    { "nodes": [...], "links": [...] }
    ```

    ou

    ``` json
    { "nodes": [...], "edges": [...] }
    ```

-   Gerar automaticamente um arquivo `.gexf`

-   Detectar atributos adicionais dos nós e adicioná-los como *node
    attributes*

-   Identificar pesos nas conexões (`weight`, `value`, `w`)

-   Aceitar múltiplos nomes para source/target (`source`, `from`,
    `target`, `to`)

-   Criar GEXF limpo, indentado e compatível com o Gephi

------------------------------------------------------------------------

## 🚀 Como usar

### 1. Execução básica

``` bash
python3 json_to_gexf_conv.py entrada.json
```

Isso gera automaticamente:

    entrada.gexf

### 2. Especificando o nome do arquivo de saída

``` bash
python3 json_to_gexf_conv.py entrada.json saida.gexf
```

### 3. Usando o parâmetro `-o`

``` bash
python3 json_to_gexf_conv.py entrada.json -o rede_convertida.gexf
```

------------------------------------------------------------------------

## 📥 Estrutura esperada do JSON

### Os campos principais são:

-   `nodes` → obrigatório
-   `links` ou `edges` → pelo menos um dos dois

### Exemplo mínimo:

``` json
{
  "nodes": [
    { "id": 1, "name": "Alice" },
    { "id": 2, "name": "Bob" }
  ],
  "links": [
    { "source": 1, "target": 2, "weight": 3 }
  ]
}
```

Atributos adicionais nos nós são automaticamente convertidos para
atributos GEXF:

``` json
{ "id": 1, "name": "Alice", "city": "Paris", "score": 8.5 }
```

------------------------------------------------------------------------

## 📊 Abrindo no Gephi

1.  Abra o Gephi\
2.  `File` → `Open`\
3.  Escolha o arquivo `.gexf` gerado\
4.  Gephi carregará automaticamente nós, arestas e atributos

------------------------------------------------------------------------

## 🧪 Exemplo de uso direto em Python

``` python
from json_to_gexf_conv import convert_json_to_gexf

convert_json_to_gexf("entrada.json", "rede.gexf")
```

Ou passando um objeto JSON diretamente:

``` python
data = {
    "nodes": [
        {"id": 1, "name": "Alice"}
    ],
    "links": []
}

convert_json_to_gexf(data, "saida.gexf")
```

------------------------------------------------------------------------

## 📂 Estrutura do repositório

    /
    ├── json_to_gexf_conv.py   # Script principal
    ├── README.md              # Este arquivo
    └── exemplos/              # (Opcional) Exemplos de JSON e GEXF

------------------------------------------------------------------------

## ⚠️ Possíveis erros

  Erro                               Significado
  ---------------------------------- --------------------------
  `Input file not found`             Caminho do JSON inválido
  `Invalid JSON file`                JSON mal formatado
  `No nodes found in JSON data`      Campo `"nodes"` ausente
  `Could not write to output file`   Permissão insuficiente

------------------------------------------------------------------------

## 📝 Licença --- MIT License

    MIT License

    Copyright (c) 2025

    Permission is hereby granted, free of charge, to any person obtaining a copy
    of this software and associated documentation files (the "Software"), to deal
    in the Software without restriction, including without limitation the rights
    to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
    copies of the Software, and to permit persons to whom the Software is
    furnished to do so, subject to the following conditions:

    The above copyright notice and this permission notice shall be included in all
    copies or substantial portions of the Software.

    THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
    IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
    FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
    AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
    LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
    OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
    SOFTWARE.


