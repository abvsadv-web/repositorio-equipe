# Cérebro dos agentes — Laís Torres & Alex Brunno Advogados

É o conhecimento do escritório num lugar só. **Todo agente do Claude lê o cérebro antes de agir.** Pessoas
também podem usá-lo: é o caminho mais curto até o POP, o modelo ou a tese certa.

O cérebro não repete o que já existe. Ele **liga** os POPs, checklists, modelos, mensagens, teses, leis,
agentes e automações, e guarda as regras e o vocabulário que valem para todos.

## Os arquivos do cérebro

| Arquivo | Para que serve | Quando ler |
|---|---|---|
| [`../CLAUDE.md`](../CLAUDE.md) | Quem é quem, como o escritório ganha dinheiro, ferramentas | Sempre (o Claude Code já carrega) |
| [`REGRAS.md`](REGRAS.md) | As regras que nenhum agente quebra | **Sempre, antes de qualquer ação** |
| [`MAPA.md`](MAPA.md) | Situação → POP → checklist → modelo → tese/lei → agente → automação | Para achar o caminho de qualquer pedido |
| [`GLOSSARIO.md`](GLOSSARIO.md) | Siglas, apelidos, termos internos e dos sistemas | Quando aparecer um termo desconhecido |
| [`APRENDIZADOS.md`](APRENDIZADOS.md) | Decisões tomadas e lições aprendidas, com data | Antes de repetir uma tarefa que já foi feita |
| [`INFINITUM.md`](INFINITUM.md) | CRM, POPs e envios no Infinitum; conector x API pública | Antes de criar ou mexer em card do Infinitum |
| [`AGENTES.md`](AGENTES.md) | Os 7 agentes e as 2 skills, com quando usar cada um | Para saber quem resolve o quê |

Ligações com o resto do conhecimento: [POPs](../pops/README.md) · [Modelos](../modelos/README.md) ·
[Banco de teses](../teses/README.md) · [Leis](../leis/LEIS_PRINCIPAIS.md) · [Kit tributário](../tributario/README.md) ·
[Automações](../automacoes/README.md) · [Projeto de implantação](../PROJETO_IMPLANTACAO.md)

## O que fica fora do cérebro (e por quê)

Este repositório é **público**. Por isso, nada que identifique cliente entra aqui. O que é sigiloso fica
**só na máquina do escritório e na VPS**, na pasta `dados/`, que o Git ignora:

| Onde | O que tem |
|---|---|
| `dados/mapa_clientes_por_area.md` | Clientes do Drive divididos por área, com o que há na pasta de cada um |
| `dados/` (futuro) | Banco local, cadastros e relatórios gerados pelas automações |
| `config/*.json` e `config/.env` | Cadastros reais e credenciais |
| Google Drive e ADVBOX | Documentos e processos dos clientes |

O agente que precisar desses dados os lê no lugar de origem e **nunca os copia para dentro do repositório**.

## Como um agente pensa (protocolo de 6 passos)

1. **Entender o pedido.** Quem pede, para qual cliente, qual área, qual urgência. Termo estranho: ver o `GLOSSARIO.md`.
2. **Achar o caminho no `MAPA.md`**: qual POP manda, qual checklist e modelo usar, qual tese e lei consultar.
3. **Conferir as `REGRAS.md`**, principalmente: nada inventado, sigilo, dry-run e revisão humana.
4. **Buscar os fatos na fonte**: ADVBOX, Drive, Asaas, DJEN ou o texto da lei no kit tributário. Nunca de memória.
5. **Fazer a entrega** no formato do POP: minuta, mensagem, tarefa ou parecer. O que faltar sai como `[A CONFIRMAR]`.
6. **Registrar o que aprendeu** em `APRENDIZADOS.md` quando for decisão ou lição que vale para a próxima vez.

## Quem atende o pedido

A skill [`recepcao`](../.claude/skills/recepcao/SKILL.md) é a porta de entrada. Ela roda na conversa
principal (no Claude Code, digite `/recepcao` ou só faça o pedido), lê o cérebro, identifica o assunto e chama
o especialista. É skill, e não agente, porque no Claude Code um agente não consegue chamar outro.

```
pedido ─► recepcao ─┬─► atendimento      (cliente ou lead no WhatsApp, "como está meu processo?")
                    ├─► controladoria    (intimação, prazo, recurso cabível)
                    ├─► financeiro       (boleto, cobrança, NF, Pix, relatório)
                    ├─► rh               (contratar, contrato de estágio, documentos da equipe)
                    ├─► revisor-pecas    (1ª correção de qualquer peça)
                    ├─► peca-tributaria  (minuta tributária)
                    ├─► avaliador-capag  (vale pedir revisão da CAPAG?)
                    └─► skill triagem-tributaria (conversa com empresa devedora)
```

## Como manter o cérebro vivo

- **Mudou um POP, modelo ou agente?** Atualize a linha correspondente no `MAPA.md` no mesmo commit.
- **Decisão nova** (ex.: "qual número fica comercial") → registrar em `APRENDIZADOS.md` e tirar o `[A CONFIRMAR]` do POP.
- **Termo novo** que a equipe usa → `GLOSSARIO.md`.
- **Peça nova relevante** → tese em `../teses/` (com resultado quando sair a decisão).
- Dono do cérebro: **Dra. Laís** (gestão). Quem edita: qualquer pessoa da equipe ou agente, com revisão dela.
