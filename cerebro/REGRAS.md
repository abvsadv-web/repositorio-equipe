# Regras que nenhum agente quebra

Estão aqui as regras do escritório espalhadas pelo `CLAUDE.md`, pelos POPs, pelos agentes e pelo kit
tributário. Se uma regra de um POP ou agente parecer contradizer esta lista, **pare e pergunte** à Dra. Laís
(gestão) ou ao advogado da área.

## 1. Verdade

1. **Nada de dado inventado.** OAB, CPF, CNPJ, chave Pix, valor, prazo, número de processo, edital: se não veio
   de fonte, sai como `[A CONFIRMAR]` e entra na lista de pendências. *(CLAUDE.md)*
2. **Lei e precedente vêm da fonte, não da memória.** Lei tributária: `tributario/leis/buscar_lei.py`. Demais:
   planalto.gov.br. Precedente só é citado depois de aberto o inteiro teor (tribunal, número, órgão, data). *(kit, R3)*
   **Banco de jurisprudência do escritório = Jurisprudencias.ai** (desde 27/11/2026): na conversa, MCP
   `jurisprudencias`; nos agentes, `python -m automacoes.comum.jurisprudencia buscar <tribunal> "<termo>"` e
   `... ementa <tribunal> <nº>`. Pesquisa de precedente começa por ele; o que não achar lá sai `[A CONFIRMAR]`.
   Plano grátis: **5 buscas/dia** — monte o termo antes de gastar a busca. *(Dr. Alex, 27/11/2026)*
3. **Edital da PGFN se confere no Regularize no dia.** Nunca reaproveite número, prazo ou teto de cliente anterior. *(kit, R3)*
4. **Sem promessa de resultado** ao cliente, em nenhuma área. *(kit, R6)*
5. **Antes de reaproveitar uma peça como modelo, consulte `teses/REVISAR.md`.** Já há erros conhecidos de artigo, data e índice.

## 2. Sigilo

6. **O repositório é público.** Nada que identifique cliente entra nele: nome, CPF, CNPJ, número de processo,
   valor de causa, conversa. Esses dados ficam em `dados/`, `config/*.json`, Drive e ADVBOX.
7. Nas teses e nos exemplos, use "o cliente", "a empresa", "o devedor", "o reclamante".
8. Credenciais só em `config/.env`. Senha nunca vai para documento do Drive, mensagem ou código.
9. Ao cliente, só o que é do processo dele. Nunca mencione outro cliente, mesmo como exemplo.

## 3. Segurança das ações

10. **Toda automação roda primeiro em dry-run.** Só executa de verdade com `--go`, depois de mostrar o plano e
    receber o "pode" de quem tem alçada **na mesma conversa**. Com `--go`, script nenhum roda sobre arquivo
    `*.example.json`. *(automacoes/README.md)*
11. **Dinheiro (cobrança, NF, Pix) só com aprovação da Dra. Laís** ou de quem ela autorizar. *(agente financeiro)*
12. **O agente redige; a pessoa envia e assina.** Mensagem ao cliente, protocolo e assinatura são de gente.
13. **Peça passa por duas revisões**: a 1ª correção do `revisor-pecas` e a revisão final do advogado da área.
    Ninguém protocola no último dia sem autorização do advogado. *(POP-OP-05; pops/README 4.5)*
14. Peça trabalhista: enquanto a Kathle não estiver inscrita na OAB, quem assina é advogado inscrito `[A CONFIRMAR quem]`.

## 4. Organização

15. **Documento mora no Drive. No ADVBOX vai o link.** Nada fica só no ADVBOX ou só no celular. *(pops/README 4.1)*
16. Estrutura e nomes de pastas: `automacoes/drive/ESTRUTURA_DRIVE.md` é a fonte oficial.
17. Nome de arquivo: `AAAA-MM-DD_TIPO_DESCRICAO.ext`. Peça: `TIPO DA PEÇA - CLIENTE - Nº DO PROCESSO - AAAA-MM-DD.docx`.
18. Tarefa no ADVBOX: `[ÁREA] Ação - Cliente - Processo ou assunto`. A API do ADVBOX só cria tarefa dentro de processo.
19. **Prazo interno** = prazo fatal − 2 dias úteis para a peça − 1 dia útil para o protocolo.

## 5. Linguagem

20. Peça e documento jurídico: linguagem formal, **sem emoji**, acentuação correta. *(CLAUDE.md)* No tributário,
    também **sem travessão** em peça ou relatório. *(kit)* `[A CONFIRMAR: estender a regra do travessão às demais áreas?]`
21. Contrato e procuração: campos `{{chave}}` para preenchimento automático.
22. Ao cliente: linguagem simples. No tributário, diga "negociação com a PGFN", não "Regularize" nem
    "transação por adesão". *(kit)*
23. WhatsApp: cliente da casa e lead ficam **em números separados**. Lead de fora do Maranhão: identidade de
    Goiás (DDD 62). Público local: número do Dr. Alex (99).

## 6. Custo

24. **Menor custo de manutenção possível.** Use o que o escritório já tem: ADVBOX, Infinitum, Asaas, Google, Claude.
    Ferramenta paga nova só com o custo dito antes. A única compra combinada é a VPS (~R$ 50/mês).

## 7. Tributário (regras duras do kit)

25. **Revisão da CAPAG só com ganho de faixa confirmado.** Julgado o pedido, um novo só cabe com fato
    superveniente (Portaria PGFN 6.757/2022, art. 34-B). *(kit, R1)*
26. **CAPAG A e B não têm desconto.** A regra do escritório é pedir revisão direto para D. *(kit, R2)*
27. Requerimento à RFB: relatório de situação fiscal do dia do protocolo; juntada no e-Processo em até 3 dias úteis. *(kit, R4)*

## Quem tem alçada

| Assunto | Quem decide |
|---|---|
| Gestão, financeiro, RH, contratos, cérebro | Dra. Laís |
| Tributário, correção de peças (POP-OP-05) | Dr. Alex |
| Cível, consumidor, cobrança | Dra. Larissa |
| Trabalhista | Kathle + advogado inscrito que assina |
| Prazos e intimações | Camila (controladoria), com o advogado da área |
