# 04 · Torre de Hanói: o k-ésimo movimento

**Tema:** recursão (árvore de recursão, raciocinar sobre a estrutura sem executá-la) · **Linguagens:** C, C++, Python · **Solução:** `solucao.c`, `solucao.cpp` ou `solucao.py`

## Conceito

A solução clássica de Hanói para `n` discos de `A` para `C` usando `B`:

1. mover `n − 1` discos de `A` para `B` (usando `C`);
2. mover o disco `n` de `A` para `C`;
3. mover `n − 1` discos de `B` para `C` (usando `A`).

São `2ⁿ − 1` movimentos. Com `n = 60`, são cerca de 10¹⁸: simular é impossível. Mas a recursão diz **onde** o movimento `k` está sem gerar os anteriores.

## Tarefa

Para cada consulta `n k`, diga qual é o `k`-ésimo movimento (contando de 1) da solução clássica acima.

## Entrada

Primeira linha: `T`. Depois `T` linhas `n k`.

## Saída

Para cada consulta, `d X Y`: o disco `d` (1 é o menor) sai do pino `X` para o pino `Y`.

## Limites

`1 ≤ T ≤ 2·10⁴`, `1 ≤ n ≤ 60`, `1 ≤ k ≤ 2ⁿ − 1`.

## Exemplo

Entrada:
```
7
3 1
3 2
3 3
3 4
3 5
3 6
3 7
```

Saída:
```
1 A C
2 A B
1 C B
3 A C
1 B A
2 B C
1 A C
```

## O que o juiz confere além da saída

- **Complexidade:** `n = 60` com `k` perto de `2⁶⁰` só passa em O(n) por consulta. Gerar a sequência não termina.
- Em C/C++, no CI, roda com AddressSanitizer/UBSan (deslocamento `1 << 59` em `int` é comportamento indefinido: use `1ULL << 59`).

## Dicas

- O passo 2 é o movimento número `2ⁿ⁻¹`. Compare `k` com ele: ou a resposta é o disco `n`, ou ela está inteira dentro do passo 1 ou do passo 3, com os pinos trocados.
- Cada nível descarta metade do problema: é uma busca binária na árvore de recursão.

## Para pensar (não é julgado)

1. Escreva a recorrência do número de movimentos, `M(n) = 2·M(n − 1) + 1`, e resolva. (O exercício 05 calcula isso para `n` até 10¹⁸.)
2. Quantas vezes o disco `d` se move no total? Qual o padrão do disco que se move no passo `k` (pense em `k` em binário)?
