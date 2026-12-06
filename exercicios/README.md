# Exercícios julgados: fundamentos (dias 1–4)

Seis exercícios com entrada/saída e juiz automático para os temas mais abstratos do cronograma: conceitos de C/C++, recursão, relações de recorrência e notação assintótica. A ideia é transformar "entendi a teoria" em algo que passa ou não passa num teste.

O juiz confere mais do que a saída: proíbe atalhos (laços no exercício de recursão, `pow`, `gcd` prontos…), exige o recurso que o tema treina (`realloc`, `qsort`, ponteiro de função) e, no CI, roda os programas em C/C++ com **AddressSanitizer/UBSan** para pegar vazamento de memória e comportamento indefinido. Nos temas de recorrência e assintótica, os limites (`n` até 10¹⁸) fazem a complexidade errada estourar o tempo.

## Status

Atualizado pelo juiz: `[x]` só quando a solução existe e passa em tudo.

| Status | Nº | Exercício | Tema | Dia | Linguagens |
| :---: | :---: | :--- | :--- | :---: | :--- |
| [ ] | 01 | [Vetor dinâmico](01_vetor_dinamico/enunciado.md) | C/C++: heap, `realloc`, `memmove` | 1 | C |
| [ ] | 02 | [Ordenação com ponteiros de função](02_ponteiros_de_funcao/enunciado.md) | C/C++: structs, ponteiros de função, `qsort` | 1 | C |
| [ ] | 03 | [Recursão sem laços](03_recursao_sem_lacos/enunciado.md) | Recursão, dividir para conquistar | 2 | C, C++ |
| [ ] | 04 | [Hanói: o k-ésimo movimento](04_hanoi_kesimo_movimento/enunciado.md) | Recursão, árvore de recursão | 2 | C, C++, Python |
| [ ] | 05 | [Recorrências com n gigante](05_relacao_de_recorrencia/enunciado.md) | Relações de recorrência, forma matricial | 3 | C, C++, Python |
| [ ] | 06 | [Classificador do Teorema Mestre](06_teorema_mestre/enunciado.md) | Notação assintótica, Teorema Mestre | 4 | C, C++, Python |

Ordem sugerida: 01 → 02 → 03 → 04 → 05 → 06. Os exercícios se encadeiam: a `potencia` do 03 vira a exponenciação de matrizes do 05; a recorrência do 04 é calculada no 05; o 06 classifica as recorrências do 03 e do 04.

## Como resolver

1. Leia o `enunciado.md` do exercício.
2. Crie `solucao.c`, `solucao.cpp` ou `solucao.py` **na pasta do exercício** (as linguagens aceitas estão no enunciado e no `regras.json`).
3. Rode o juiz na raiz do repositório:

   ```bash
   python scripts/judge.py        # todos
   python scripts/judge.py 03     # só o exercício 03
   ```

4. Responda as perguntas de "Para pensar" no fim de cada enunciado (não são julgadas, mas são a parte que fixa a teoria).

## Estrutura

```text
exercicios/
├── README.md                  # este arquivo (a tabela de status é atualizada pelo juiz)
└── NN_nome/
    ├── enunciado.md
    ├── regras.json            # linguagens, padrões proibidos/obrigatórios, tempo limite
    ├── solucao.<c|cpp|py>     # a sua solução
    └── tests/<k>.in, <k>.out  # o teste 1 é o exemplo do enunciado
```

## O juiz

[`scripts/judge.py`](../scripts/judge.py), no mesmo formato do juiz do repositório Problemas-SBC. Para cada solução:

1. **Linguagem:** recusa a que não está em `regras.json`.
2. **Regras estáticas:** procura os padrões `proibido` e `obrigatorio` no código, ignorando comentários e strings, e diz a linha do que violou.
3. **Testes:** compila (`gcc -std=c17 -O2` / `g++ -std=c++20 -O2`) e compara a saída por tokens, com tempo limite por teste.
4. **Memória (C/C++):** recompila com `-fsanitize=address,undefined` e roda os testes de novo, com tempo limite 5× maior. Vazamento, acesso inválido ou comportamento indefinido reprovam. No Windows com MinGW o ASan não existe; o juiz avisa e pula essa etapa, que roda no CI.

No GitHub, o workflow [`judge.yml`](../.github/workflows/judge.yml) roda o juiz em cada pull request que mexe em `exercicios/` e commita a tabela de status atualizada.

## Regenerar os testes

Os testes foram gerados por soluções de referência (fora do repositório, para não entregar a resposta). Se mudar um enunciado, ajuste os `.in`/`.out` à mão ou gere de novo com uma solução sua que já passou.
