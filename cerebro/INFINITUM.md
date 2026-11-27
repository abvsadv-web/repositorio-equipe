# Infinitum — como os agentes usam

Integrado em 27/11/2026. Os IDs (organização, POPs, fases, campos) ficam em `config/infinitum.json`,
fora do Git. Nunca copiar IDs nem dados de lead para este repositório.

## Dois caminhos de acesso

| Caminho | Quem usa | Para quê |
|---|---|---|
| **Conector do Claude** (ferramentas `infinitum_*`) | Agentes nas conversas | Ler e criar cards, mover fase, criar tarefa, consultar cadastro de Clientes |
| **API pública** (`automacoes/comum/infinitum.py`, token `INFINITUM_PUBLIC_TOKEN` em `config/.env`) | Scripts da VPS | Envio por card, webhook, exportação no backup semanal |

## POPs que importam

| POP no Infinitum | Uso | POP do escritório |
|---|---|---|
| **CRM Comercial** | Todo lead entra em NOVO LEAD. Cadência PRIMEIRO/SEGUNDO/TERCEIRO DIA → REUNIÃO → LINK ENVIADO → VENDA GANHA → ATIVAR CLIENTE (cria card na Ativação sozinho) | ATD-02, TRIB-01 |
| **Ativação do cliente** | Onboarding pós-contrato | ATD-03 |
| **Envios automáticos** | Fila de WhatsApp dos scripts (`mensageria.modo = infinitum_card`). Não criar card à mão | — |
| Produção jurídica inicial, Protocolo, Peticionamento | Modelos do Infinitum, ainda não usados; processo continua no ADVBOX | — |

## Campos do lead (CRM Comercial)

- **NOVO LEAD:** Origem, Área da demanda, Número de entrada (62 ou 99), Urgência, Encaminhar para,
  Cidade/UF, CNPJ.
- **PRIMEIRO DIA (tributário):** valor aproximado da dívida, regime, situação da dívida, gatilho,
  quem decide.
- **REUNIÃO REALIZADA:** motivo de desqualificação (jurídico), procuração no e-CAC.

## Regras

1. Lead fica no Infinitum; só vai para o ADVBOX quando fecha contrato (ATD-02).
2. Urgência "Audiência, bloqueio ou penhora iminente" = ligar para a Dra. Laís na hora.
3. Agente **cria e preenche** card; **não move** para VENDA GANHA, PERDIDO ou DESQUALIFICADO
   sem ordem de uma pessoa.
4. Excluir campo, POP ou automação no Infinitum: só com ordem expressa.
5. A automação "Card criado → envia WhatsApp" está **desligada** até alguém conferir na tela que
   ela pega telefone e texto do card e sai pelo número certo.

## Pendências

- Token da API pública em `config/.env` (`INFINITUM_PUBLIC_TOKEN`).
- Apagar na tela o campo "Origem" antigo da fase NOVO LEAD (ficou duplicado).
- Ajustar na tela os motivos de perda do CRM (ainda os genéricos do modelo).
- Arquivar os POPs antigos "Processo Comercial" e "Custumer Sucess" (vazios ou quase).
- Asaas: carteira não conectada no Infinitum (precisa da chave de API do Asaas).
- Publijus sem OAB: a intimação já vem pelo Sync Atende Direito; ligar só se quiserem tudo num lugar.
- Cadastrar a equipe como usuária do Infinitum (hoje só o Dr. Alex).
