# Verificador de termos
## Uso

```bash
python wordcheck.py query.txt
```

Durante a execução, digite termos a testar e pressione **Enter**.
Use `exit` para encerrar.

## Exemplo

```
Número de cartas: 148
palavra a tentar: BRASILIAM
Número de cartas encontradas: 182
Termo adicionou 34 cartas ao total, salvo no arquivo
palavra a tentar: "Rio Grande"
Número de cartas encontradas: 183
Termo adicionou 1 cartas ao total, salvo no arquivo
palavra a tentar: Bahia
Número de cartas encontradas: 185
Termo adicionou 2 cartas ao total, salvo no arquivo
palavra a tentar: Brasilia
Número de cartas encontradas: 235
Termo adicionou 50 cartas ao total, salvo no arquivo
palavra a tentar: exit
```

## Descrição

* Recebe um arquivo `.txt` com termos iniciais de busca.
* Testa novos termos digitados e verifica se aumentam o número de cartas encontradas.
* Salva automaticamente os termos que ampliam os resultados.

