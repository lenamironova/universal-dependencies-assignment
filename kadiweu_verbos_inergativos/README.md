# Conjugação de verbos inergativos do kadiwéu

## Objetivo

Implementação de um transdutor de estados finitos em Foma
para a conjugação dos verbos inergativos *aloqon* 'nadar'
e *gaan* 'cantar', com base no exemplo (1) e na seção 2.1
de Nevins e Sandalo (2010).

## Implementação

O modelo segue uma abordagem realizacional da morfologia
e é organizado em três módulos:

- **Morph:** define as raízes verbais e as combinações
  de traços morfossintáticos permitidas.
- **Real:** associa os traços morfossintáticos aos
  seus expoentes morfológicos.
- **Phon:** aplica as regras fonológicas e remove
  as fronteiras de morfemas.

O transdutor final é obtido pela composição:

```xfst
define Grammar Morph .o. Real .o. Phon;
```

A alternância entre os prefixos w- e y- da terceira pessoa
do singular é tratada lexicalmente, conforme a ressalva
feita pelos autores na nota 5.

A posição de coda é aproximada pelos contextos
pré-consonantal e final de palavra. A implementação
não pretende fornecer um modelo completo da fonologia
ou da silabificação do kadiwéu.

## Estrutura dos arquivos

- `kadiweu.xfst`: implementação dos transdutores.
- `tests/cases.txt`: casos de teste positivos e negativos.
- `tests/run_tests.py`: script de execução dos testes.

## Como reproduzir os resultados

### Requisitos

- Foma, incluindo flookup.
- Python 3.

Em Ubuntu, o Foma pode ser instalado com:

```bash
sudo apt-get update
sudo apt-get install -y foma
```

### Compilação

A partir do diretório que contém o arquivo kadiweu.xfst:

```bash
foma -f kadiweu.xfst
```

O script gera os arquivos .fst correspondentes aos módulos
individuais e ao transdutor final.

### Execução dos testes

```bash
python3 tests/run_tests.py
```

Os testes verificam a aplicação e a não aplicação das
regras fonológicas, os módulos de morfotática e realização
mórfica, a geração e a análise das dez formas gramaticais,
e a rejeição de entradas não licenciadas.

### Uso interativo

Execute:

```bash
foma
```

No ambiente interativo:

```text
load stack grammar.fst
down aloqon+V+1+PL
up jaloqo
```

Resultados esperados:

```text
jaloqonaGa
aloqon+V+1+SG
```

## Paradigmas

| Pessoa e número | aloqon 'nadar' | gaan 'cantar' |
|---|---|---|
| 1SG | jaloqo | jigaa |
| 2 | aloqoni | agaani |
| 1PL | jaloqonaGa | jigaanaGa |
| 3SG | waloqo | yigaa |
| 3PL | naloqonaGa | nigaanaGa |

## Verificação

A projeção inferior do transdutor final é comparada ao
conjunto das dez formas de superfície esperadas.

A projeção superior é comparada ao conjunto das análises
definidas pela morfotática.

Além disso, todas as correspondências entre análises
e formas de superfície são verificadas nos dois sentidos.

Os dois testes de equivalência devem retornar 1,
e todos os casos de teste devem ser aprovados.

Assim, verifica-se que o transdutor gera todas e somente
as formas previstas para os dois verbos.

## Uso de IA generativa

O ChatGPT (OpenAI) e o Claude (Anthropic) foram utilizados
como ferramentas de apoio na elaboração e revisão do
código, dos casos de teste e da documentação.

## Referência

NEVINS, Andrew; SANDALO, Filomena.
Markedness and morphotactics in Kadiwéu
[+participant] agreement. Morphology, 2010.

https://doi.org/10.1007/s11525-010-9165-2
