# 05 · Relações de recorrência com n gigante

**Tema:** relações de recorrência (lineares, não homogêneas, forma matricial) · **Linguagens:** C, C++, Python · **Solução:** `solucao.c`, `solucao.cpp` ou `solucao.py`

## Conceito

Muita coisa em algoritmos é uma recorrência linear:

| Recorrência | `a b c T₀ T₁` |
|---|---|
| Fibonacci: `F(n) = F(n−1) + F(n−2)` | `1 1 0 0 1` |
| Chamadas do `fib` recursivo ingênuo: `C(n) = C(n−1) + C(n−2) + 1` | `1 1 1 1 1` |
| Movimentos de Hanói: `M(n) = 2·M(n−1) + 1` | `2 0 1 0 1` |

Com `n` até 10¹⁸ não dá para iterar. A saída é escrever a recorrência como **produto de matrizes** e elevar a matriz à potência `n` por quadrados sucessivos, em O(log n).

## Tarefa

Para cada consulta `a b c T₀ T₁ n`, calcule `T(n) mod (10⁹ + 7)`, onde

```
T(n) = a·T(n−1) + b·T(n−2) + c,   para n ≥ 2
```

## Entrada

Primeira linha: `Q`. Depois `Q` linhas `a b c T₀ T₁ n`.

## Saída

Uma linha por consulta: `T(n) mod 1000000007`.

## Limites

`1 ≤ Q ≤ 1000`, `0 ≤ a, b, c, T₀, T₁ < 10⁹ + 7`, `0 ≤ n ≤ 10¹⁸`.

## Exemplo

Entrada:
```
6
1 1 0 0 1 10
1 1 1 1 1 10
2 0 1 0 1 10
2 0 1 0 1 64
1 1 0 0 1 1000000000000000000
3 0 0 1 1 0
```

Saída:
```
55
177
1023
582344007
209783453
1
```

Linha 2: `fib(10)` ingênuo faz 177 chamadas. Linha 4: resolver Hanói com 64 discos leva `2⁶⁴ − 1` movimentos (aqui, módulo 10⁹ + 7).

## O que o juiz confere além da saída

- **Complexidade:** `n` até 10¹⁸ só passa em O(log n) por consulta.
- Em C/C++, no CI, roda com AddressSanitizer/UBSan (estouro de `long long` com sinal é comportamento indefinido: reduza mod p a cada multiplicação).

## Dicas

- O termo constante `c` cabe na matriz se o vetor de estado ganhar um `1`:
  ```
  | T(n)   |   | a b c |   | T(n−1) |
  | T(n−1) | = | 1 0 0 | · | T(n−2) |
  | 1      |   | 0 0 1 |   | 1      |
  ```
- `Mᵏ` por quadrados sucessivos é a mesma ideia de `potencia` do exercício 03, só que com matrizes 3×3.

## Para pensar (não é julgado)

1. Resolva no papel: `C(n) = C(n−1) + C(n−2) + 1` com `C(0) = C(1) = 1`. Mostre que `C(n) = 2·F(n+1) − 1` e confira com a linha 2 do exemplo.
2. Qual a relação entre os autovalores de `[[1,1],[1,0]]` e o crescimento `φⁿ` de Fibonacci? E por que isso diz que o `fib` ingênuo é Θ(φⁿ)?
