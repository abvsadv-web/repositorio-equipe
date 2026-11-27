---
name: pecas-no-drive-cliente
description: "Toda peça criada vai para o Google Drive, dentro da pasta do cliente em CLIENTES — não fica só no computador."
metadata:
  node_type: memory
  type: feedback
  originSessionId: 5b2cd590-77ee-4979-bf12-aadd2c538748
  modified: 2026-11-17T01:05:33.960Z
---

Toda peça/minuta que eu criar deve ser enviada ao Google Drive, **dentro da pasta do próprio cliente** em "CLIENTES" (pasta-mãe id 1oU9mDkgAX9JNED_fcolHApeSg-Q5LGJD, conta escritorio@). Ex.: Isadora → pasta "ISADORA MELO " (1kxcXzsZ3WBt15dRazhuf32MyX5bAa8eC). Se o cliente não tiver pasta, localizar/criar dentro de CLIENTES antes de subir.

**Why:** Dr. Alex pediu em 16/11/2026 ("toda peça criada deve ir ao drive na pasta de clientes, e colocada lá dentro"); a equipe revisa pelo Drive/ADVBOX, não pela máquina local.

**How to apply:**
- Subir com `create_file`, `disableConversionToGoogleType: true`, nome no padrão `MINUTA - TIPO - CLIENTE - Nº - AAAA-MM-DD.docx`.
- Referência por sha256 falha com espaços no caminho: copiar para o scratchpad antes.
- A API do Drive não troca conteúdo de arquivo: nova versão = arquivo novo "v2" e a antiga renomeada "SUPERADA (usar v2)", com bloqueio de edição.
- Existe outra pasta "CLIENTES" criada em 17/11/2026 (id 1A7nqRgnSBmxuSzike1mEECnKC9KUm8Ex, reorganização do Drive): confirmar com o Dr. Alex qual vale se a migração avançar.
- Também vale para o ADVBOX: a API não anexa arquivo nem edita tarefa (sem PUT /posts); o link do Drive vai no comentário ao criar a tarefa.

Relacionado: [[pecas-timbrado-padrao]], [[advbox-integracao]], [[usuario-alex]].
