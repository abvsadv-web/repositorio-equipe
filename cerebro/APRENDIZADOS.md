# Aprendizados e decisões

Registro do que já foi decidido ou descoberto, para nenhum agente refazer o caminho. Uma linha por item, com
data e fonte. **Sem dado de cliente** (o repositório é público). O mais recente fica em cima.

Formato: `AAAA-MM-DD · área · o que aprendemos/decidimos · fonte`

---

## 2026-11-27

- **Controladoria (Sync)** · Desde 27/11/2026 as intimações vêm do Sync (Atende Direito; `python -m automacoes.comum.sync`). O prazo do Sync é só ponto de partida: na 1ª rodada ele marcou prazo de perito, banco e parte contrária como nosso, usou embargos de 5 dias onde cabia apelação/agravo interno de 15 úteis, ignorou o dobro da Fazenda e somou feriados locais (30/11 DF, 08/12 GO/MA) não conferidos. Sempre ler o ato nos autos e recalcular em `prazos.py`. No TJGO (Projudi) e em segredo de justiça o Sync não traz o teor: conferir no tribunal antes de dar ciência. Ciência no Sync (`tratar_intimacao`) só com --go e depois da tarefa criada. · controladoria

## 2026-11-23

- **Fontes dos autos** · O ADVBOX quase nunca guarda a decisão: o DJEN público (comunicaapi.pje.jus.br/api/v1/comunicacao?numeroProcesso=<20 dígitos>)
  traz o inteiro teor das decisões publicadas; a íntegra também costuma estar no e-mail em que o cliente avisa da ação. Documentos juntados
  pela parte contrária (fichas financeiras etc.) só existem no PJe. · produção de peças em lote
- **Controladoria** · Antes de redigir, ler o histórico inteiro do processo no ADVBOX e os e-mails ao cliente: já houve tarefa antiga superada por
  decisão de estratégia (revelia combinada), peça já protocolada por outra pessoa e tarefa "PROTOCOLAR" aberta com versão velha (risco de protocolo
  duplicado). O ADVBOX também já registrou prazo fatal errado: conferir sempre na comunicação do PJe/eproc. · produção de peças em lote
- **Fazenda Pública (cálculo)** · Intimação para "memória de cálculo discriminada e atualizada" não se cumpre pedindo Contadoria: a peça traz o
  demonstrativo do art. 534 do CPC e a Contadoria fica como subsidiária (art. 524, §2º); a Contadoria já devolveu processos por falta de atribuição.
  A EC 136/2025 reescreveu o art. 3º da EC 113/2021: revisar modelos de cálculo contra Estados e Municípios (ADCT, art. 97, §16). · cumprimento de sentença
- **Servidor público** · Ação contra a Fazenda sempre com tópico de prescrição (Decreto 20.910/32) explicando o termo inicial; inconstitucionalidade
  incidental vai na fundamentação, não no pedido; não fundamentar gratificação em equiparação com colega (SV 37); liminar para incluir vantagem esbarra
  no art. 1.059 do CPC e na Lei 9.494/97; conferir o teto do Juizado da Fazenda (60 salários mínimos) antes de escolher o rito. · correção de iniciais
- **Servidor público (liminar de vantagem)** · O TJMA está dividido. A 2ª CDP concedeu liminar contra Imperatriz para corrigir vencimento, citando a
  ADI 4296, que derrubou o art. 7º, §2º, da Lei 12.016 (AI 0805363-08.2025.8.10.0000). A 1ª CDP negou liminar para mudar a base da insalubridade,
  por exaurimento do mérito e porque a servidora já recebia o adicional (AI 0833300-90.2025.8.10.0000). Como pedir: só a implantação daqui para frente,
  com os atrasados e os reflexos no mérito; vantagem de lei com valor fixado (ato vinculado) e não "aumento"; tutela de evidência do art. 311, IV, de
  forma subsidiária, depois da contestação. Quando a verba já é paga com base errada (ex.: insalubridade sobre salário mínimo contra o art. 60 do
  Estatuto), a liminar pede a correção do cálculo e se apoia no AI 0805363. Distinguir do AI 0833300: lá a lei fixava a base e a servidora queria
  outra; aqui a lei manda o vencimento e o Município usa outra base. A urgência é a diferença mensal que vai virar precatório. · nov/2026
- **Custas no TJMA (parcelamento)** · O parcelamento judicial das custas tem base no art. 98, §§ 5º e 6º, do CPC e no art. 14-B, parágrafo único, da
  Lei Estadual 9.109/2009 (incluído pela Lei 10.534/2016). A RESOL-GP 41/2019 limita a 4 parcelas por guia, exige decisão judicial e veda custas
  abaixo de R$ 800 (art. 3º). Acórdãos de 2025 e 2026 falam em "até seis vezes": conferir a norma vigente. Sem decisão judicial, o próprio
  cliente pode parcelar no cartão de crédito, arcando com os juros (art. 1º, §2º). No Juizado da Fazenda não há custas em 1º grau. · nov/2026
- **Gratuidade** · Antes de alegar gratuidade "parcial", ler o dispositivo: se a decisão diz "indefiro" e só reduziu ou parcelou custas, a peça precisa
  reconhecer isso (art. 98, §§ 5º e 6º, CPC). · embargos de declaração
- **Tutela de urgência alheia** · Pedido de modificação ou reconsideração não suspende o prazo do agravo (art. 1.015, I, CPC): controlar o prazo em
  paralelo. Em busca e apreensão de equipamento com dados, incluir pedido subsidiário que proteja os dados (depositário sem formatar, acesso
  supervisionado). · petição cível
- **Tributário (transação PGFN)** · Cliente com transação ativa que deixa nova inscrição sem regularizar por 90 dias (Portaria PGFN 6.757/2022,
  art. 5º, XI) corre risco de rescisão de todos os acordos (Lei 13.988/2020, art. 4º): toda nova CDA ou protesto de cliente com transação deve ser
  triado por esse prazo. · parecer sobre protesto
- **Tributário (execução fiscal municipal)** · Conferir se o pedido administrativo citado na peça foi feito no CNPJ certo (empresas do mesmo grupo se
  confundem) e se o processo indicado na CDA é de lançamento ou de parcelamento. Exceção da empresa não pede exclusão do sócio (art. 18 CPC): o sócio
  entra como excipiente. · exceção de pré-executividade
- **Tributário (isenção PcD)** · O critério de manifestação antes dos 18 anos vem de definições infralegais da deficiência intelectual; contra ele:
  reserva de lei (CTN 97, VI, 99, 111 e 176), distinção entre deficiência mental e intelectual (Convenção/LBI) e isonomia com deficiência física
  adquirida. · ação de isenção de IPVA
- **Ferramentas** · O scratchpad em /private/tmp é apagado entre sessões: não guardar ali nada que precise sobreviver (gerador de peças, timbrado).
  Tabela em python-docx no timbrado precisa de bordas manuais (não há estilo "Table Grid"). · infraestrutura

## 2026-11-16

- **Trabalhista (RO, revisão)** · (1) Não pedir no RO horas extras ou intervalo calculados sobre jornada fixada pela
  sentença que vai além da jornada alegada na inicial: é inovação da causa de pedir (arts. 141/492 CPC) e convida
  recurso da ré por extra petita; o ganho seguro costuma estar no divisor/limite contratual da própria inicial.
  (2) Súmula 8 TST: documento de fato ocorrido antes da sentença (ex.: certidão de nascimento) não é "documento novo".
  (3) Conferir no TRCT se o aviso foi trabalhado ou indenizado antes de invocar a OJ 82, e conferir o ID do TRCT que a
  sentença cita antes de repeti-lo. (4) Pedir baixa da CTPS em data anterior à fixada pela sentença pode não ter
  interesse: atacar a modalidade, não a data. · revisão de minuta

- **Trabalhista (RO)** · Antes de pedir em embargos ou recurso a "inclusão no dispositivo" de parcela deferida só na
  fundamentação, conferir se ela foi pedida na inicial: se não foi, é extra petita e pedir a inclusão chama atenção
  para o vício. Embargos de declaração interrompem o prazo do RO (art. 897-A, §3º, CLT): a minuta pode ser feita antes,
  mas o protocolo espera a decisão dos embargos. Ata que registra "testemunha preclusa" sem protesto enfraquece
  nulidade por cerceamento (art. 795 CLT); preferir pedir julgamento direto pelo TRT (art. 1.013, §3º, CPC). · caso real

- **Peças** · DECIDIDO (Dr. Alex): toda peça sai no timbrado oficial do Drive ("Papel Timbrado - Torres e Viana .docx")
  e no padrão das petições da casa: Arial 12 justificado, recuo de 2 cm, 18 pt entre parágrafos; endereçamento
  "AO JUÍZO DE DIREITO DA ..." em negrito centralizado; títulos "1. DOS FATOS" em negrito, caixa alta e sublinhados;
  citação de lei/julgado em Arial 10 com recuo de 5 cm; pedidos "a)", "b)"; fecho "Termos em que, / Pede deferimento.",
  "Cidade/UF, data do protocolo.", nome, OAB e "(Assinado eletronicamente)". O rodapé do timbrado é imagem ancorada no
  cabeçalho: usar margem inferior de ~4 cm, senão o texto passa por cima. Conferir exportando PDF (o QuickLook não
  pagina direito). · pedido do Dr. Alex
- **Penal** · Resposta à acusação, pontos que a 1ª minuta errou: (1) cliente partícipe sem cargo responde por peculato
  se sabia da condição funcional do corréu (art. 30 do CP) e o conceito de funcionário é amplo (art. 327, §1º): a tese é
  ausência de ciência/adesão, não só "não era funcionária"; (2) absolvição sumária (art. 397, III) olha só o "fato
  narrado": negar fatos vai para justa causa (art. 395, III) ou instrução; (3) peculato culposo pressupõe que a cliente
  era funcionária e é incompatível com ANPP (vira menor potencial ofensivo): não misturar na mesma peça; (4) ANPP pedido
  "sem reconhecimento de fato" e com remessa ao órgão superior se o MP recusar (art. 28-A, §14); (5) denúncia já recebida:
  pedir reconsideração do recebimento, não só rejeição; (6) rol de testemunhas é preclusivo nesta peça (máx. 8, art. 401);
  (7) não qualificar o corréu como funcionário na peça da defesa. · revisor-pecas
- **ADVBOX** · Tarefa "petição inicial" em processo onde o cliente é RÉU significa a primeira peça da defesa: conferir o polo
  no contrato antes de redigir. O ADVBOX não guarda denúncia, intimações nem movimentações recentes de vários processos;
  o conteúdo dos autos vem do PJe (e o DJEN, público, só traz o que foi publicado). Já houve processo ativo marcado como
  encerrado no ADVBOX. · caso real
- **ADVBOX (API)** · `GET /posts` aceita no máximo 1 ano entre `date_start` e `date_end`; filtra por `user_id`. Ao listar
  pendências de alguém, buscar também datas FUTURAS: tarefas "PRAZO FATAL" costumam ter data no próprio vencimento.
  `GET /posts/{id}` devolve 401. O download de documento devolve link do S3 que vale 5 minutos. · integração ADVBOX
- **Penal** · Prazo do CPP é contínuo (art. 798): rodar `prazos.py` com `--corridos`. Em edital penal, os "15 dias"
  costumam ser o prazo do próprio edital (art. 361), não a defesa preliminar do art. 514; ler o corpo do edital.
  Na troca de advogado, o prazo do art. 396, parágrafo único, pode ter começado com o defensor anterior. · revisor-pecas
- **Tributário** · A LC 236/2026 renumerou o art. 174 do CTN para §1º e incluiu novas causas de interrupção da
  prescrição (mediação, arbitragem, sentença de extinção da execução por falta de bens, falência). As teses de
  prescrição da casa citavam só a LC 208/2024: revisar antes de usar. · `tributario/leis/` (CTN 174) e `teses/REVISAR.md`
- **Tributário** · Há dois bancos de teses complementares: `teses/04-tributario.md` (peças reais: execução fiscal,
  isenções) e `tributario/teses/` (transação/PGFN). O cruzamento está no começo do arquivo 04. · banco de teses
- **Teses** · Banco montado com 45 peças reais do Drive: 143 teses em 7 áreas e 53 pontos a revisar. Quase
  nenhuma peça registra o resultado. Preencher o resultado quando sair a decisão é a prioridade. · `teses/README.md`
- **Teses** · Não há peça de família, previdenciário, penal nem agro no Drive. Essas áreas ainda não têm tese. · leitura do Drive
- **Cível** · Os modelos com juros de "1% ao mês" para dívida sem taxa combinada precisam seguir a Lei 14.905/2024
  (art. 406 do CC: Selic menos IPCA). · `teses/REVISAR.md`
- **Cível** · O prazo dos embargos monitórios está no art. 702 do CPC, não no art. 701, §2º (erro em peça da casa). · `teses/REVISAR.md`
- **Processual** · Tema 1.424/STJ (2026): gratuidade de pessoa jurídica exige prova contábil completa. Vale contra o
  adversário e também quando pedimos gratuidade para cliente empresa. · `teses/01-processual-civil.md`
- **Drive** · O Drive tem ~3.700 arquivos e ~700 pastas, quase tudo em "Meu Drive" da conta do escritório. O Drive
  compartilhado "TORRES E VIANA ADVOGADOS" aparece vazio. O padrão de subpastas varia entre clientes e há ~300
  arquivos duplicados. A reorganização segue `automacoes/drive/ESTRUTURA_DRIVE.md`. · mapeamento do Drive
- **Drive** · O material de marketing (carrosséis, reels, identidade visual) está em contas da agência e do
  designer, não do escritório. Risco de perda se o compartilhamento for retirado: copiar para o Drive do escritório. · mapeamento do Drive
- **Segurança** · Senhas não devem ficar em documento do Drive. Usar gerenciador de senhas. · mapeamento do Drive
- **GitHub** · O repositório `abvsadv-web/automa-es` foi tornado **privado** em 16/11/2026. A regra de não pôr
  dado de cliente no repositório continua valendo (ele pode ser compartilhado com terceiros). · configuração do GitHub
- **Drive / LGPD** · Havia arquivos e pastas de clientes abertos para "qualquer pessoa com o link" (guias de
  FGTS/INSS, documentos bancários, pastas inteiras de cliente). A lista para fechar está em `dados/` (só local).
  Regra nova: **compartilhar com o cliente sempre por e-mail específico, nunca por link aberto.** · rubber duck
- **Controladoria** · O POP-OP-02 define prazo interno = fatal − 2 dias úteis (peça pronta) − 1 dia útil
  (protocolo), mas `automacoes/controladoria/prazos.py` calcula só fatal − 2. Decidir se o script passa a
  calcular a data de protocolo. · rubber duck

- **Tributário / modelos** · Na contagem dos 90 dias da remessa à PGFN, débito declarado só começa a contar 30 dias
  depois da primeira intimação (Portaria MF 447/2018, art. 2º, § 1º, II): relacionar só débitos vencidos há mais de
  120 dias. O texto oficial da 447 traz "Lei 4.320, de 1946" (é 1964): transcrever até "Dívida Ativa da União (...)".
  Para clientes de MA, PA e TO, o foro do DF e o do domicílio estão no mesmo TRF1. · modelos 16 a 18

## Decisões pendentes (tirar daqui quando decidir)

- Qual WhatsApp fica comercial e qual fica para os clientes da casa.
- Quem assina as peças trabalhistas até a Kathle se inscrever na OAB.
- Ferramenta de assinatura eletrônica.
- Se a regra "sem travessão" vale para todas as áreas ou só para o tributário.
- Fechar os 21 links abertos do Drive com dado sigiloso (lista em `dados/drive_links_abertos.md`).
- Se o script de prazos passa a calcular a data de protocolo (fatal − 3 dias úteis).
