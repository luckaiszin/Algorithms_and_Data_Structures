# 03 · Recursão sem laços

**Tema:** recursão (caso base, redução do problema, recursão de cauda, dividir para conquistar) · **Linguagens:** C, C++ · **Solução:** `solucao.c` ou `solucao.cpp`

## Conceito

Todo laço pode virar recursão. Aqui **não pode haver nenhum laço no arquivo inteiro**, nem para ler a entrada: o `main` também é recursivo. É o jeito de treinar a pergunta "qual é o caso base e como o problema diminui?".

## Tarefa

Processe `Q` comandos:

| Comando | Saída |
|---|---|
| `soma_digitos n` | Soma dos dígitos decimais de `n` |
| `inverte s` | `s` de trás para frente |
| `palindromo s` | `SIM` se `s` é palíndromo, senão `NAO` |
| `binario n` | `n` em binário, sem zeros à esquerda (`0` para `n = 0`) |
| `mdc a b` | Máximo divisor comum (`a` e `b` não são ambos zero; `mdc(0, b) = b`) |
| `potencia a b m` | `aᵇ mod m` (com `0⁰ = 1`; para `m = 1` a resposta é `0`) |

## Entrada

Primeira linha: `Q`. Depois `Q` linhas, uma por comando.

## Saída

Uma linha por comando.

## Limites

- `1 ≤ Q ≤ 1000`
- `0 ≤ n, a, b ≤ 10¹⁸` (use `unsigned long long` / `long long`)
- `1 ≤ m ≤ 10⁹`
- `1 ≤ |s| ≤ 1000`, só letras minúsculas

## Exemplo

Entrada:
```
7
soma_digitos 98765
inverte recursao
palindromo arara
palindromo pilha
binario 10
mdc 84 36
potencia 3 200 1000
```

Saída:
```
35
oasrucer
SIM
NAO
1010
12
1
```

## O que o juiz confere além da saída

- **Proibidos** (fora de comentários e strings): `for`, `while`, `do`, `goto`, `std::for_each`, `transform`, `accumulate`, `reverse`, `strrev`, `gcd`/`__gcd`, `pow`, `bitset`, `itoa`.
- **Complexidade:** com `b` até 10¹⁸, `potencia` em O(b) não termina no tempo; só a versão de dividir para conquistar, O(log b), passa.
- No CI, roda com AddressSanitizer/UBSan.

## Dicas

- Leitura recursiva: `void processa(int restantes) { if (restantes == 0) return; /* lê e responde um */ processa(restantes - 1); }`.
- `potencia`: `aᵇ = (a^(b/2))²·(a se b é ímpar)`. Reduza `a mod m` antes; `(10⁹)²` ainda cabe em 64 bits.
- `binario`: imprima primeiro `n / 2`, depois `n % 2`. Por que essa ordem dispensa inverter a string?
- `palindromo`: compare as pontas e chame para o miolo (índices, não cópias da string).

## Para pensar (não é julgado)

1. Qual a profundidade máxima da pilha de chamadas em cada comando? Qual delas cresce com `n` e qual cresce com `log n`?
2. `mdc` de Euclides é recursão de cauda. O que um compilador com `-O2` pode fazer com ela? E com `soma_digitos`, escrita de forma ingênua?
