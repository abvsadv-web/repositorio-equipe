# Banco de teses do escritório

Teses extraídas das **peças reais do escritório** guardadas no Google Drive: petições, recursos, pareceres,
contestações, monitórias e contratos. Leitura feita em 16/11/2026, com **45 peças lidas na íntegra** e
**143 teses** registradas. Em 23/11/2026 entraram mais **31 teses `SP`**, sobre o servidor público municipal de Imperatriz. Elas vieram de pesquisa pública, não de peça do escritório.

| Área | Arquivo | Teses | Responsável |
|---|---|---:|---|
| Processual civil | [01-processual-civil.md](01-processual-civil.md) | 25 | Larissa / Alex |
| Cível — cobrança, monitória e responsabilidade civil | [02-civel-cobranca.md](02-civel-cobranca.md) | 12 | Larissa / Laís |
| Trabalhista e sindical | [03-trabalhista.md](03-trabalhista.md) | 45 | Kathle |
| Tributário | [04-tributario.md](04-tributario.md) | 43 | Alex |
| Administrativo — servidor público | [05-administrativo-servidor.md](05-administrativo-servidor.md) | 34 | Alex |
| Consumidor | [06-consumidor.md](06-consumidor.md) | 5 | Larissa |
| Contratos e imobiliário | [07-contratos-imobiliario.md](07-contratos-imobiliario.md) | 10 | Laís |

**Rede neural:** cada tese é uma nota em [`notas/`](notas/), ligada às leis ([`../leis/notas/`](../leis/notas/)),
aos precedentes ([`precedentes/`](<precedentes/00 Precedentes.md>)), ao POP, ao agente e às teses irmãs. No Obsidian,
o gráfico mostra essas ligações. Os arquivos de área acima são os hubs, e **a nota é a fonte da tese**. Para
acrescentar uma tese, crie a nota em `notas/` no mesmo formato das outras (com a seção "Sinapses") e ponha a linha
dela na tabela do hub da área.

**Antes de reaproveitar uma peça como modelo, consulte [REVISAR.md](REVISAR.md)**: são 53 pontos
encontrados na leitura, como artigo citado errado, dispositivo que faltou, data impossível ou tese com ponto fraco.

As leis mais usadas estão em [../leis/LEIS_PRINCIPAIS.md](../leis/LEIS_PRINCIPAIS.md).

**Tributário:** além do arquivo 04, há o **kit tributário do Dr. Alex** em [`../tributario/`](../tributario/README.md),
com 21 teses de transação e PGFN, 19 leis em texto vigente com busca, o avaliador da CAPAG e o painel. O começo do
[04-tributario.md](04-tributario.md) mostra quais temas aparecem nos dois bancos e por qual deles começar.

## Como ler cada tese

- **ID**: o prefixo indica o lote de leitura (`C1`/`C2` cível, `TO` trabalhista e outros, `TR` tributário).
  Ele não muda, então pode ser citado em tarefa do ADVBOX ou em correção de peça.
- **Fundamentos e precedentes**: transcritos **como estão na peça**. Nada foi completado de memória.
  Quando falta algo relevante, isso aparece em uma linha separada, "Observação do revisor".
- **Peça de origem**: ID do arquivo no Google Drive. Para abrir, use
  `https://drive.google.com/open?id=<ID>`.
- **Resultado**: só aparece quando o próprio arquivo mostra o desfecho. Quase todas as peças estão em
  "não consta". **Preencher o resultado quando sair a decisão** é o que transforma esta lista em banco
  de teses vencedoras.

## Sigilo

Os nomes de clientes, partes, CPFs, CNPJs e números dos processos do escritório foram retirados. Os números
que aparecem são de **precedentes publicados**. A relação de cliente por área, que tem nomes, fica em
`dados/mapa_clientes_por_area.md`, fora do Git.

## Como manter

1. Cada peça nova relevante (inicial, contestação, recurso, parecer) entra aqui com uma tese por bloco,
   no mesmo formato.
2. Quando sair a decisão, atualize o campo **Resultado** e a data.
3. O agente `revisor-pecas` (em `.claude/agents/`) pode consultar esta pasta na primeira correção das peças.

## Lacunas: áreas sem peça lida

Família/curatela, previdenciário, penal e agro ainda não têm tese registrada. Não foram encontradas peças
dessas áreas no Drive, ou as que existem são só documentos do cliente. A Larissa pode começar o previdenciário por aqui.
