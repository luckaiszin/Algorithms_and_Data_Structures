# 06 · Classificador do Teorema Mestre

**Tema:** notação assintótica (Θ, comparação de crescimento, Teorema Mestre) · **Linguagens:** C, C++, Python · **Solução:** `solucao.c`, `solucao.cpp` ou `solucao.py`

## Conceito

Algoritmos de dividir para conquistar têm custo

```
T(n) = a·T(n/b) + Θ(nᵈ · logᵏ n)
```

`a` subproblemas de tamanho `n/b`, mais o trabalho de dividir e juntar. O Teorema Mestre compara o trabalho das folhas, `n^(log_b a)`, com o da raiz, `nᵈ`:

| Caso | Condição | Resultado |
|---|---|---|
| 1 (folhas dominam) | `a > bᵈ` | `Θ(n^(log_b a))` |
| 2 (equilíbrio) | `a = bᵈ` | `Θ(nᵈ · logᵏ⁺¹ n)` |
| 3 (raiz domina) | `a < bᵈ` | `Θ(nᵈ · logᵏ n)` |

(Com `f(n)` polinomial vezes log, a condição de regularidade do caso 3 sempre vale.)

## Tarefa

Para cada linha `a b d k`, imprima o caso e a ordem Θ no **formato canônico**.

## Formato canônico

A ordem é o produto, nesta ordem, de:

- **potência de n:** omitida se o expoente é 0; `n` se é 1; `n^E` caso contrário. No caso 1, `E = log_b a`: se `a` é potência exata de `b`, `E` é inteiro (`n^3`); senão, `E` com **4 casas decimais** (`n^1.5850`).
- **potência de log:** omitida se o expoente é 0; `log n` se é 1; `log^E n` caso contrário.

Saída por linha: `<caso> <ordem>`, ex.: `2 n log n`, `1 n^1.5850`, `3 n^2 log^3 n`.

## Entrada

Primeira linha: `Q`. Depois `Q` linhas `a b d k`.

## Limites

`1 ≤ Q ≤ 1000`, `1 ≤ a ≤ 10⁶`, `2 ≤ b ≤ 10`, `0 ≤ d ≤ 6`, `0 ≤ k ≤ 5`.

## Exemplo

Entrada:
```
8
2 2 1 0
1 2 0 0
3 2 1 0
7 2 2 0
8 2 2 0
4 2 2 1
1 2 1 0
2 2 1 1
```

Saída:
```
2 n log n
2 log n
1 n^1.5850
1 n^2.8074
1 n^3
2 n^2 log^2 n
3 n
2 n log^2 n
```

Por linha: merge sort, busca binária, Karatsuba, Strassen, multiplicação de matrizes por blocos ingênua, …

## O que o juiz confere além da saída

- Em C/C++, no CI, roda com AddressSanitizer/UBSan.

## Dicas

- Compare `a` com `bᵈ` em **inteiros** (`bᵈ ≤ 10⁶`). Comparar `log_b a` com `d` em ponto flutuante erra justamente no caso 2.
- Para saber se `log_b a` é inteiro, multiplique `b` por ele mesmo até alcançar ou passar `a`.

## Para pensar (não é julgado)

1. Desenhe a árvore de recursão de `T(n) = 2T(n/2) + n`: quanto custa cada nível, e quantos níveis há? Por que isso dá `n log n`?
2. `T(n) = 2T(n/2) + n/log n` não cabe nesta tabela (`k = −1`). Qual é a resposta? (Dica: a soma dos níveis vira uma série harmônica.)
3. Escreva a recorrência dos exercícios 03 (`potencia`) e 04. Em que caso cada uma cai? Elas cabem no Teorema Mestre?
