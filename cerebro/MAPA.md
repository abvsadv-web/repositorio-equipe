# Mapa do conhecimento: de cada situação até a ferramenta certa

Procure a situação na coluna da esquerda e siga a linha. Os caminhos são relativos à raiz do repositório.
Se a situação não estiver aqui, a skill `recepcao` decide e registra a nova linha.

Siglas da tabela: **POP** = `pops/`, **CK** = `checklists/`, **MOD** = `modelos/`, **MSG** = `mensagens/`,
**TES** = `teses/`, **LEI** = `leis/LEIS_PRINCIPAIS.md`, **KIT** = `tributario/`, **AUT** = `automacoes/`.

---

## 1. Atendimento e comercial

| Situação | POP | Checklist / Modelo / Mensagem | Agente | Automação |
|---|---|---|---|---|
| Cliente de assessoria mandou mensagem | [ATD-01](../pops/POP-ATD-01-atendimento-cliente-assessoria.md) | [MSG-01](../mensagens/MSG-01-atendimento-cliente-da-casa.md) | [atendimento](AGENTES.md#atendimento) | Infinitum (Módulo 1) |
| "Como está meu processo?" | [ATD-01](../pops/POP-ATD-01-atendimento-cliente-assessoria.md) | [MSG-01](../mensagens/MSG-01-atendimento-cliente-da-casa.md) | [atendimento](AGENTES.md#atendimento) | AUT `atendimento/status_processo.py` |
| Lead novo (assessoria, causa) | [ATD-02](../pops/POP-ATD-02-atendimento-lead-comercial.md) | [MSG-05](../mensagens/MSG-05-lead-abordagem-e-follow-up.md) | [atendimento](AGENTES.md#atendimento) | Infinitum: card no CRM Comercial ([INFINITUM](INFINITUM.md)) |
| Lead tributário (dívida com a União) | [ATD-02](../pops/POP-ATD-02-atendimento-lead-comercial.md) → [TRIB-01](../pops/POP-TRIB-01-primeiro-contato-e-diagnostico.md) | [MSG-05](../mensagens/MSG-05-lead-abordagem-e-follow-up.md); CK [DIAG-02](../checklists/diagnostico/CK-DIAG-02-tributario.md) | skill [triagem-tributaria](AGENTES.md#triagem-tributaria) | KIT [motor/](../tributario/motor//README.md), `consulta/` |
| Fechou cliente novo | [ATD-03](../pops/POP-ATD-03-onboarding-cliente-novo.md) | MOD [01](../modelos/01_procuracao_pf.md)/[02](../modelos/02_procuracao_pj.md) (procuração), MOD [05](../modelos/05_contrato_assessoria_mensal.md)/[06](../modelos/06_contrato_tributario_exito.md)/[07](../modelos/07_contrato_causa_avulsa.md) (contrato); [MSG-04](../mensagens/MSG-04-boas-vindas-cliente-novo.md), [MSG-07](../mensagens/MSG-07-lembretes-cobranca-financeira.md); CK [DIA-04](../checklists/dia-a-dia/CK-DIA-04-procuracao-contrato-preposicao.md) | [atendimento](AGENTES.md#atendimento) + [financeiro](AGENTES.md#financeiro) | AUT `financeiro/nova_cobranca.py`, `drive/criar_estrutura.py` |
| Empresa entrou na assessoria (diagnóstico) | [ATD-03](../pops/POP-ATD-03-onboarding-cliente-novo.md) | CK [DIAG-01](../checklists/diagnostico/CK-DIAG-01-trabalhista-preventivo.md) a [DIAG-05](../checklists/diagnostico/CK-DIAG-05-oficina-mecanica-autopecas.md) (oficina: [DIAG-05](../checklists/diagnostico/CK-DIAG-05-oficina-mecanica-autopecas.md)) | advogado da área | — |
| Cliente mandou documento pelo WhatsApp | [ATD-01](../pops/POP-ATD-01-atendimento-cliente-assessoria.md) | [MSG-02](../mensagens/MSG-02-cobranca-de-documentos.md) (se faltar algo) | [atendimento](AGENTES.md#atendimento) | AUT `drive/documento_whatsapp.py`, `drive/receptor_webhook.py` |
| Falta documento do cliente | [ATD-03](../pops/POP-ATD-03-onboarding-cliente-novo.md) / [OP-03](../pops/POP-OP-03-contestacao-trabalhista.md) / [OP-04](../pops/POP-OP-04-execucao-cobranca-monitoria.md) | [MSG-02](../mensagens/MSG-02-cobranca-de-documentos.md) (cadência) | [atendimento](AGENTES.md#atendimento) | — |
| Trocar o número de WhatsApp | Módulo 1 | [MSG-06](../mensagens/MSG-06-aviso-mudanca-de-numero.md) | [atendimento](AGENTES.md#atendimento) | — |

## 2. Processos e prazos (controladoria)

| Situação | POP | Checklist / Modelo / Mensagem | Agente | Automação |
|---|---|---|---|---|
| Ler as intimações do dia | [OP-02](../pops/POP-OP-02-controladoria-intimacoes.md) | — | [controladoria](AGENTES.md#controladoria) | AUT `controladoria/djen.py`, `intimacoes.py` |
| "É embargos, agravo ou apelação?" | [OP-02](../pops/POP-OP-02-controladoria-intimacoes.md) (árvore de decisão) | TES [01-processual-civil.md](../teses/01-processual-civil.md) | [controladoria](AGENTES.md#controladoria) | AUT `controladoria/classificador.py` |
| Calcular prazo fatal e interno | [OP-02](../pops/POP-OP-02-controladoria-intimacoes.md) | — | [controladoria](AGENTES.md#controladoria) | AUT `controladoria/prazos.py` (+ `feriados_locais.json`) |
| Intimação para recolher custas | [OP-01](../pops/POP-OP-01-recolhimento-de-custas.md) | [MSG-03](../mensagens/MSG-03-guia-de-custas.md) | [controladoria](AGENTES.md#controladoria) + [atendimento](AGENTES.md#atendimento) | — |
| Audiência trabalhista | [OP-03](../pops/POP-OP-03-contestacao-trabalhista.md) | MOD [04](../modelos/04_carta_preposicao_trabalhista.md) (preposição); CK [DIA-02](../checklists/dia-a-dia/CK-DIA-02-reclamacao-trabalhista-recebida.md) | advogado trabalhista | — |

## 3. Peças por área

| Situação | POP | Checklist / Modelo | Teses e leis | Agente |
|---|---|---|---|---|
| Qualquer peça pronta para corrigir | [OP-05](../pops/POP-OP-05-correcao-de-pecas.md) | — | TES [REVISAR.md](../teses/REVISAR.md) (erros já conhecidos) | [revisor-pecas](AGENTES.md#revisor-pecas) |
| Cobrança, monitória, execução (cliente credor) | [OP-04](../pops/POP-OP-04-execucao-cobranca-monitoria.md) | CK [DIA-01](../checklists/dia-a-dia/CK-DIA-01-cobranca-execucao-monitoria.md); MOD [12](../modelos/12_notificacao_extrajudicial_cobranca.md) (notificação antes), MOD [07](../modelos/07_contrato_causa_avulsa.md) (contrato) | TES [02-civel-cobranca.md](../teses/02-civel-cobranca.md), [01-processual-civil.md](../teses/01-processual-civil.md); LEI cível | advogado cível + [revisor-pecas](AGENTES.md#revisor-pecas) |
| Oficina cobrando associação de proteção veicular | [OP-04](../pops/POP-OP-04-execucao-cobranca-monitoria.md) | CK [DIA-01](../checklists/dia-a-dia/CK-DIA-01-cobranca-execucao-monitoria.md) | TES [02-civel-cobranca.md](../teses/02-civel-cobranca.md) (monitória contra associação, NF + autorização por evento) | advogado cível |
| Cliente executado (bloqueio, penhora) | [OP-04](../pops/POP-OP-04-execucao-cobranca-monitoria.md) | — | TES [01-processual-civil.md](../teses/01-processual-civil.md) (desbloqueio, excesso) | advogado cível |
| Reclamação trabalhista recebida (cliente empregador) | [OP-03](../pops/POP-OP-03-contestacao-trabalhista.md) | CK [DIA-02](../checklists/dia-a-dia/CK-DIA-02-reclamacao-trabalhista-recebida.md); MOD [04](../modelos/04_carta_preposicao_trabalhista.md) | TES [03-trabalhista.md](../teses/03-trabalhista.md) (vínculo, experiência, insalubridade, cálculos); LEI trabalhista | advogado trabalhista + [revisor-pecas](AGENTES.md#revisor-pecas) |
| Dúvida sobre convenção coletiva da oficina | — | CK [DIAG-01](../checklists/diagnostico/CK-DIAG-01-trabalhista-preventivo.md) | TES [03-trabalhista.md](../teses/03-trabalhista.md) (parecer CCT SINDIREPA) | advogado trabalhista |
| Advertência, suspensão, justa causa | — | CK [DIAG-01](../checklists/diagnostico/CK-DIAG-01-trabalhista-preventivo.md) | TES [03-trabalhista.md](../teses/03-trabalhista.md) (disciplinar) + [REVISAR.md](../teses/REVISAR.md) | advogado trabalhista |
| Oficina: cliente recusou serviço / garantia | — | CK [DIA-03](../checklists/dia-a-dia/CK-DIA-03-termo-de-recusa-servico-oficina.md); MOD [10](../modelos/10_oficina_termo_recusa_servico.md), MOD [11](../modelos/11_oficina_contrato_servicos_consumidor.md) | TES [06-consumidor.md](../teses/06-consumidor.md) | Dra. Laís |
| Reclamação no PROCON contra oficina | — | CK [DIAG-04](../checklists/diagnostico/CK-DIAG-04-consumidor.md) | TES [06-consumidor.md](../teses/06-consumidor.md); LEI consumidor (CDC art. 14, §3º) | advogado cível |
| Servidor público municipal (vacância, ATS, férias, piso, insalubridade, FUNDEF, temporários) | — | Triagem no plano do núcleo (`research_notes/servidor-imperatriz/`) | TES [05-administrativo-servidor.md](../teses/05-administrativo-servidor.md) (SP-01 a SP-30); LEI [Estatuto 1.593/2015](<../leis/notas/Lei 1.593-2015 Imperatriz - Estatuto do Servidor.md>), [Lei Orgânica](<../leis/notas/Lei Orgânica de Imperatriz.md>) | Dr. Alex |
| Contrato (servidão, veículo financiado, prestação de serviço) | — | MOD da área | TES [07-contratos-imobiliario.md](../teses/07-contratos-imobiliario.md) | Dra. Laís |

## 4. Tributário (produto do Dr. Alex)

| Situação | POP | Ferramenta | Teses e leis | Agente |
|---|---|---|---|---|
| Achar empresas devedoras (prospecção) | [TRIB-01](../pops/POP-TRIB-01-primeiro-contato-e-diagnostico.md) | KIT `motor/motor_autonomo.py` | — | — |
| Raio-x de um CNPJ antes da reunião | [TRIB-01](../pops/POP-TRIB-01-primeiro-contato-e-diagnostico.md) | KIT `consulta/consultar_cnpj.py` | — | — |
| Conversa ou reunião com empresa devedora | [TRIB-01](../pops/POP-TRIB-01-primeiro-contato-e-diagnostico.md) | CK [DIAG-02](../checklists/diagnostico/CK-DIAG-02-tributario.md) | KIT [teses/](../teses//README.md) | skill [triagem-tributaria](AGENTES.md#triagem-tributaria) |
| Levantar o passivo (e-CAC, Regularize, CDAs) | [TRIB-02](../pops/POP-TRIB-02-procuracao-e-levantamento-do-passivo.md) | KIT [ia/system_prompt_tributarista.md](../tributario/ia/system_prompt_tributarista.md) | — | [peca-tributaria](AGENTES.md#peca-tributaria) |
| Vale pedir revisão da CAPAG? | [TRIB-03](../pops/POP-TRIB-03-analise-capag-e-parecer.md) | KIT `capag/avaliar_capag.py` | KIT T03 a T05; Portaria 6.757 | [avaliador-capag](AGENTES.md#avaliador-capag) |
| Proposta e contrato | [TRIB-04](../pops/POP-TRIB-04-proposta-e-fechamento.md) | KIT `produto/`; MOD [06](../modelos/06_contrato_tributario_exito.md) | — | Dr. Alex |
| Adesão à transação, remessa à PGFN, art. 14-A | [TRIB-05](../pops/POP-TRIB-05-adesao-a-transacao.md) | — | KIT T01, T02, T06, T07, T17 a T21 | [peca-tributaria](AGENTES.md#peca-tributaria) |
| Acompanhar parcelas da transação | [TRIB-06](../pops/POP-TRIB-06-acompanhamento-mensal.md) | — | KIT T17, T18 | estagiário do tributário |
| Defesa em execução fiscal (CDA, prescrição, sócio) | — | — | TES [04-tributario.md](../teses/04-tributario.md) (TR-01 a TR-28) + KIT T08 a T14 | [peca-tributaria](AGENTES.md#peca-tributaria) + [revisor-pecas](AGENTES.md#revisor-pecas) |
| Isenção (IPVA de TEA, IR por doença grave) | — | — | TES [04-tributario.md](../teses/04-tributario.md) (TR-26, TR-29 a TR-38) | [peca-tributaria](AGENTES.md#peca-tributaria) |
| Clínica no lucro presumido (equiparação hospitalar) | — | — | TES [04-tributario.md](../teses/04-tributario.md) (TR-39 a TR-41) | [peca-tributaria](AGENTES.md#peca-tributaria) |
| Conferir texto de lei tributária | — | `python tributario/leis/buscar_lei.py <SIGLA> <art>` | KIT [leis/00_INDICE.md](../tributario/leis/00_INDICE.md) | qualquer agente |

## 5. Gestão: financeiro, RH, Drive, backup

| Situação | POP | Modelo / Mensagem | Agente | Automação |
|---|---|---|---|---|
| Cobrar cliente (avulso ou 12 boletos) | [ATD-03](../pops/POP-ATD-03-onboarding-cliente-novo.md) / Módulo 2 | [MSG-07](../mensagens/MSG-07-lembretes-cobranca-financeira.md) | [financeiro](AGENTES.md#financeiro) | AUT `financeiro/nova_cobranca.py`, `regua_cobranca.py` |
| Nota fiscal (antes ou depois do pagamento) | Módulo 2 | — | [financeiro](AGENTES.md#financeiro) | AUT `financeiro/nota_fiscal.py` |
| Relatório financeiro do dia | Módulo 2 | — | [financeiro](AGENTES.md#financeiro) | AUT `financeiro/relatorio_diario.py` |
| Pagar equipe e despesas fixas | [ADM-02](../pops/POP-ADM-02-pagamento-mensal.md) | — | [financeiro](AGENTES.md#financeiro) | AUT `financeiro/pagamentos.py` |
| Contratar ou regularizar colaborador | [ADM-01](../pops/POP-ADM-01-contratacao-de-colaborador.md) | MOD [08](../modelos/08_contrato_associacao_advogado.md) (associação), MOD [09](../modelos/09_termo_compromisso_estagio.md) (estágio) | [rh](AGENTES.md#rh) | AUT `rh/colaborador.py`, `rh/assinatura.py` |
| Organizar o Drive / pasta de cliente | Módulo 4 | [automacoes/drive/ESTRUTURA_DRIVE.md](../automacoes/drive/ESTRUTURA_DRIVE.md) | — | AUT `drive/criar_estrutura.py`, `migrar_docs_advbox.py` |
| Backup semanal | Módulo 7 | — | — | AUT `backup/backup_semanal.py`, `exportar_infinitum.py` |
| Relatório de anúncios (Meta) | Módulo 8 | — | — | AUT `marketing/relatorio_anuncios.py` (em construção) |

---

## Onde está cada tipo de conhecimento

| Preciso de... | Está em |
|---|---|
| Passo a passo de uma rotina | [pops/](../pops//README.md) (índice em [pops/README.md](../pops/README.md)) |
| Lista do que pedir ou conferir | `checklists/` |
| Documento para preencher | [modelos/](../modelos//README.md) (índice em [modelos/README.md](../modelos/README.md)) |
| Texto de WhatsApp | `mensagens/` |
| Argumento jurídico já usado pelo escritório | [teses/](../teses//README.md) (índice em [teses/README.md](../teses/README.md)) |
| Argumento de transação ou PGFN | `tributario/teses/` |
| Lei: qual usar | [leis/LEIS_PRINCIPAIS.md](../leis/LEIS_PRINCIPAIS.md) |
| Lei: texto vigente (tributário) | `tributario/leis/` |
| Erro conhecido em modelo ou peça | [teses/REVISAR.md](../teses/REVISAR.md) e [tributario/teses/00_INDICE.md](../tributario/teses/00_INDICE.md) (seção 6) |
| Como rodar uma automação | [automacoes/README.md](../automacoes/README.md) |
| Plano e cronograma da implantação | [PROJETO_IMPLANTACAO.md](../PROJETO_IMPLANTACAO.md) |
| Clientes por área (sigiloso) | [dados/mapa_clientes_por_area.md](../dados/mapa_clientes_por_area.md) (só local) |


Veja também: [Agentes e skills](AGENTES.md) · [Regras](REGRAS.md) · [Glossário](GLOSSARIO.md) · [Aprendizados](APRENDIZADOS.md) · [Índice dos POPs](../pops/README.md) · [Banco de teses](../teses/README.md) · [Leis](../leis/LEIS_PRINCIPAIS.md) · [Kit tributário](../tributario/README.md)
