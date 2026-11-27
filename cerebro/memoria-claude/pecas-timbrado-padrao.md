---
name: pecas-timbrado-padrao
description: "Toda peça/minuta do escritório sai no papel timbrado oficial do Drive e na formatação das petições reais — nunca em documento \"cru\"."
metadata:
  node_type: memory
  type: feedback
  originSessionId: 24ee909c-a91d-4958-b02c-e15f884e6813
  modified: 2026-11-16T23:47:19.746Z
---

Peça processual sempre no **papel timbrado oficial** ("Papel Timbrado - Torres e Viana .docx", Drive id 1s9OLEAJdkawSgAFVp-OKs8xg6qkIxpKF) e no padrão das petições reais do escritório:
- Arial 12, justificado, recuo 1ª linha 2 cm, 18 pt depois do parágrafo, entrelinha ~1,15.
- Endereçamento "AO JUÍZO DE DIREITO DA ... /UF" em negrito centralizado; títulos numerados "1. DOS FATOS" em negrito, caixa alta, sublinhados.
- Citação (lei/julgado): Arial 10, recuo esquerdo 5 cm.
- Pedidos "a)", "b)" sem recuo; fecho "Termos em que, / Pede deferimento." centralizado, "Cidade/UF, data do protocolo.", nome, OAB, "(Assinado eletronicamente)".
- Margem inferior ~4 cm: o rodapé do timbrado é imagem ancorada no cabeçalho e o texto passa por cima com a margem original.

**Why:** Dr. Alex reclamou (16/11/2026) que a primeira minuta saiu sem timbrado e fora do padrão.
**How to apply:** gerar o .docx com `automacoes/pecas/modelo_para_timbrado.py <modelo.md> <saida.docx> --base <docx no timbrado> [--dados x.json]` (no repositório desde 23/11/2026: numera seções e pedidos sozinho e põe em amarelo o que falta preencher). Base = qualquer minuta já no timbrado ou o timbrado do Drive. Conferir exportando PDF com `tell application "/Applications/Pages.app"` (o nome "Pages" sozinho abre o Pages Creator Studio e falha); o QuickLook não pagina certo.
