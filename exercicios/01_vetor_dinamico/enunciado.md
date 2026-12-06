# 01 · Vetor dinâmico

**Tema:** C/C++ (heap, `realloc`, aritmética de ponteiros, `memmove`) · **Linguagem:** C · **Solução:** `solucao.c`

## Conceito

É o motor por trás do `std::vector` e do `ArrayList`: um bloco contíguo na heap que dobra quando enche e encolhe quando fica vazio demais. É a evolução do catálogo de [`application.c`](<../../C&C++_Concepts/app/application.c>), agora com política de capacidade exata (o juiz confere a capacidade).

## Tarefa

Implemente um vetor de `int` que começa com **tamanho 0 e capacidade 0** (nenhuma alocação) e processe os comandos:

| Comando | Efeito | Saída |
|---|---|---|
| `push x` | Insere `x` no fim | — |
| `pop` | Remove o último | O valor removido, ou `EMPTY` |
| `get i` | Lê a posição `i` (base 0) | O valor, ou `OUT_OF_RANGE` |
| `set i x` | Escreve `x` na posição `i` | Nada, ou `OUT_OF_RANGE` |
| `insert i x` | Insere `x` na posição `i`, deslocando o resto para a direita (`0 ≤ i ≤ tamanho`) | Nada, ou `OUT_OF_RANGE` |
| `erase i` | Remove a posição `i`, deslocando o resto para a esquerda | O valor removido, ou `OUT_OF_RANGE` |
| `size` | — | `tamanho capacidade` |

**Política de capacidade** (é ela que o juiz confere):

- **Crescer:** antes de `push`/`insert`, se `tamanho == capacidade`, a capacidade vira `1` (se era 0) ou o dobro.
- **Encolher:** depois de `pop`/`erase`, se `capacidade > 1` e `tamanho ≤ capacidade / 4` (divisão inteira), a capacidade cai pela metade.

## Entrada

Primeira linha: `Q`. Depois `Q` linhas, uma por comando.

## Saída

Uma linha por comando que produz saída.

## Limites

`1 ≤ Q ≤ 2·10⁵`, `|x| ≤ 10⁹`, no máximo 500 comandos `insert`.

## Exemplo

Entrada:
```
12
push 10
push 20
push 30
size
get 1
insert 0 5
get 0
erase 2
size
pop
pop
pop
```

Saída:
```
3 4
20
5
20
3 4
30
10
5
```

No último `pop` o tamanho vai a 0 e a capacidade cai de 2 para 1.

## O que o juiz confere além da saída

- Só C. Precisa usar `realloc` e `free`; vetor estático com 1000 posições ou mais é recusado.
- No CI (Linux), roda de novo com **AddressSanitizer/UBSan**: vazamento de memória, acesso fora do bloco ou uso depois do `free` reprovam, mesmo com a saída certa.

## Dicas

- `realloc` pode devolver `NULL`: guarde o resultado num ponteiro temporário antes de sobrescrever o original.
- Para `insert`/`erase`, `memmove` (não `memcpy`: as regiões se sobrepõem).
- Encapsule tudo numa `struct Vetor { int *dados; size_t tamanho, capacidade; }` e passe `struct Vetor *` para as funções.

## Para pensar (não é julgado)

1. Por que dobrar a capacidade dá custo **amortizado** O(1) por `push`, e somar uma constante (capacidade + 10) dá O(n)?
2. Por que encolher em `≤ 1/4` e não em `≤ 1/2`? Pense numa sequência que alterna `push` e `pop` bem na fronteira.
