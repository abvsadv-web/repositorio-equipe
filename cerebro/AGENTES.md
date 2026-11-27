# Agentes e skills do escritório

Gerado a partir de `.claude/` (pasta oculta, que o Obsidian não mostra). Para mudar um agente, edite o arquivo em `.claude/` e gere esta nota de novo.

Porta de entrada: [recepcao](#recepcao). Regras: [REGRAS](REGRAS.md). Mapa: [MAPA](MAPA.md).

## atendimento

- **Tipo:** agente
- **Arquivo:** `.claude/agents/atendimento.md`
- **Quando usar:** Agente de atendimento do escritório. Use para redigir respostas a clientes de assessoria e a leads no padrão dos POPs (primeira resposta, pedido de informações, cobrança de documentos, boas-vindas, "como está meu processo?"), para consultar o andamento no ADVBOX e traduzir em linguagem simples, e para arquivar no Drive um documento que o cliente mandou pelo WhatsApp (com tarefa no ADVBOX). Acione quando alguém colar uma mensagem de cliente ou pedir uma resposta.

## avaliador-capag

- **Tipo:** agente
- **Arquivo:** `.claude/agents/avaliador-capag.md`
- **Quando usar:** Avalia a CAPAG (capacidade de pagamento) de uma empresa na PGFN e diz se vale pedir a revisao, com base na Portaria PGFN 6.757/2022 (arts. 21 a 34-B). Le os prints do Regularize, a situacao fiscal do e-CAC e os demonstrativos do contador; monta o caso, roda tributario/capag/avaliar_capag.py e entrega o parecer com veredito, travas, vetores contestaveis e a lista de documentos que faltam. Use antes de qualquer pedido de revisao da CAPAG.

## controladoria

- **Tipo:** agente
- **Arquivo:** `.claude/agents/controladoria.md`
- **Quando usar:** Agente de controladoria. Use para ler as intimações do dia (DJEN por OAB), classificar (mero andamento, embargos de declaração, agravo, apelação, recurso ordinário, outros), calcular prazo fatal e interno em dias úteis, criar as tarefas com prazo no ADVBOX e responder a dúvida "é caso de embargos, agravo ou apelação?". Acione para rotina de publicações, conferência de prazo ou dúvida de recurso cabível.

## financeiro

- **Tipo:** agente
- **Arquivo:** `.claude/agents/financeiro.md`
- **Quando usar:** Agente financeiro do escritório (BPO). Use para cobrança de clientes no Asaas (contrato avulso ou 12 boletos da assessoria), régua de lembretes pelo WhatsApp, nota fiscal antes ou depois do pagamento, relatório diário (entradas, saídas, inadimplentes, margem, custo da equipe) e pagamento da equipe e das despesas fixas por Pix agendado. Acione quando alguém falar em boleto, cobrança, inadimplente, nota fiscal, Pix da equipe, pagamento, saldo ou relatório financeiro.

## peca-tributaria

- **Tipo:** agente
- **Arquivo:** `.claude/agents/peca-tributaria.md`
- **Quando usar:** Redige minuta de relatorio de passivo fiscal, parecer, pedido de remessa a PGFN, recurso administrativo, embargos a execucao fiscal ou excecao de pre-executividade, sempre para revisao do advogado.

## revisor-pecas

- **Tipo:** agente
- **Arquivo:** `.claude/agents/revisor-pecas.md`
- **Quando usar:** Primeira correção de peça processual com critérios objetivos, antes da revisão final do advogado da área (POP-OP-05). Use quando houver uma minuta pronta (.docx, .pdf ou .md) para revisar — contestação, recurso, inicial, manifestação. Devolve um parecer com status APROVADA, APROVADA COM RESSALVAS ou NÃO APROVADA e a lista numerada de ajustes, apontando o parágrafo.

## rh

- **Tipo:** agente
- **Arquivo:** `.claude/agents/rh.md`
- **Quando usar:** Agente de RH do escritório. Use para admitir ou regularizar colaborador (estagiário, advogado associado, empregado, apoio) — checklist de documentos por vínculo, pasta do colaborador no Drive, geração do contrato a partir de modelos/, envio para assinatura, controle do que falta e arquivamento de comprovantes de pagamento na pasta de cada um. Acione quando falarem em contratar, contrato de estágio, associação, documentos da equipe ou comprovante de pagamento de colaborador.

## recepcao

- **Tipo:** skill
- **Arquivo:** `.claude/skills/recepcao/SKILL.md`
- **Quando usar:** Porta de entrada de qualquer pedido do escritório Laís Torres & Alex Brunno. Lê o cérebro (cerebro/), identifica área, cliente, urgência e o caminho no MAPA, confere as REGRAS e chama o agente ou a skill certa (atendimento, controladoria, financeiro, rh, revisor-pecas, peca-tributaria, avaliador-capag, triagem-tributaria). Use no começo de toda conversa de trabalho, quando o pedido não disser qual agente usar ou quando misturar assuntos.

## triagem-tributaria

- **Tipo:** skill
- **Arquivo:** `.claude/skills/triagem-tributaria/SKILL.md`
- **Quando usar:** Transforma a conversa ou a reuniao com uma empresa devedora em triagem util - debitos e sua origem, fase, execucao fiscal, parcelamentos, CAPAG, teses candidatas com a prova de cada uma, gatilhos de prazo e o que ainda falta perguntar.

