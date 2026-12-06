# 02 · Ordenação com ponteiros de função

**Tema:** C/C++ (structs, ponteiros de função, callbacks, `qsort`) · **Linguagem:** C · **Solução:** `solucao.c`

## Conceito

`qsort` não sabe nada sobre os seus dados: quem decide a ordem é a função comparadora que você passa por ponteiro. Aqui o critério de ordenação só é conhecido em tempo de execução, então o programa precisa **montar a comparação a partir de ponteiros de função**.

## Tarefa

Leia `N` alunos (`nome idade nota`) e responda `Q` consultas. Cada consulta traz uma lista de chaves de ordenação; imprima os nomes na ordem pedida.

Uma consulta é `k chave₁ ordem₁ … chaveₖ ordemₖ`, com `chave ∈ {nome, idade, nota}` e `ordem ∈ {asc, desc}`. Compare pela primeira chave; em caso de empate, pela segunda; e assim por diante. **Se empatar em todas, desempate por `nome` crescente.**

Nomes são comparados como `strcmp` (ordem ASCII: maiúsculas antes de minúsculas).

## Entrada

```
N
nome idade nota      (N linhas)
Q
k chave ordem ...    (Q linhas)
```

## Saída

Uma linha por consulta, com os `N` nomes separados por espaço.

## Limites

`1 ≤ N ≤ 2·10⁴`, `1 ≤ Q ≤ 50`, `1 ≤ k ≤ 3`, nomes únicos com 1 a 12 letras, `0 ≤ idade, nota ≤ 1000`.

## Exemplo

Entrada:
```
4
ana 20 900
bruno 22 700
carla 20 700
davi 22 900
3
1 nota desc
2 idade asc nota asc
1 nome desc
```

Saída:
```
ana davi bruno carla
carla ana bruno davi
davi carla bruno ana
```

## O que o juiz confere além da saída

- Só C. Precisa usar `qsort`, `malloc`/`calloc`, `free` e **declarar um ponteiro de função** (algo como `int (*f)(...)`).
- No CI, roda com AddressSanitizer/UBSan (vazamentos e acessos inválidos reprovam).

## Dicas

- Uma comparadora por chave: `int cmp_nome(const Aluno *, const Aluno *)`, `cmp_idade`, `cmp_nota`.
- `typedef int (*Comparador)(const Aluno *, const Aluno *);` e uma tabela `Comparador criterios[3]` com o sinal (+1/−1) de cada nível.
- `qsort` em C padrão não aceita contexto extra na comparadora. Como a comparadora sabe quais critérios usar? (variável global ou `static` no arquivo: é o jeito clássico; repare no custo dele.)
- `desc` com desempate final `asc` em `nome`: inverter a lista inteira no fim dá a resposta errada.

## Para pensar (não é julgado)

1. O `qsort` da glibc é estável? Se fosse, como dava para resolver a consulta de várias chaves só com ordenações de uma chave?
2. Por que a comparadora recebe `const void *` e não `const Aluno *`? O que o `qsort` precisa saber, e o que não precisa?
