#!/bin/zsh
# Pauta diaria das 8h (seg a sex), disparada pelo launchd:
#   ~/Library/LaunchAgents/br.torresviana.pauta-diaria.plist
# 1) pauta_diaria.py: ADVBOX -> dados/pautas/AAAA-MM-DD.md + tarefa para o Dr. Alex no ADVBOX
# 2) Claude (sem interacao): junta a agenda do Google e envia o e-mail
# Log: dados/pautas/log/AAAA-MM-DD.log
# Rodar na mao:  zsh automacoes/controladoria/pauta_diaria.sh

set -u
RAIZ=/Applications/automacoes/automa-es
DESTINO=escritorio@torresevianaadvogados.com
HOJE=$(date +%Y-%m-%d)
DOW=$(date +%u)          # 1 = segunda ... 5 = sexta
mkdir -p "$RAIZ/dados/pautas/log"
LOG="$RAIZ/dados/pautas/log/$HOJE.log"
exec >>"$LOG" 2>&1
echo "=== $(date) ==="
cd "$RAIZ" || exit 1

[ -f "dados/pautas/.feito-$HOJE" ] && { echo "ja enviado hoje"; exit 0; }

.venv/bin/python -m automacoes.controladoria.pauta_diaria --go || { echo "ERRO no ADVBOX"; exit 1; }

# binario do Claude Code: o da extensao do VS Code mais recente (o caminho muda a cada atualizacao)
CLAUDE=$(ls -d "$HOME"/.vscode/extensions/anthropic.claude-code-*/resources/native-binary/claude 2>/dev/null | sort -V | tail -1)
[ -x "$CLAUDE" ] || { echo "ERRO: claude nao encontrado"; exit 1; }

case $DOW in
  1) EXTRA="Hoje é segunda-feira: consulte também a agenda da SEMANA ATUAL (de hoje até domingo) e inclua a seção 'Pauta da semana'." ;;
  5) EXTRA="Hoje é sexta-feira: consulte também a agenda da PRÓXIMA SEMANA (segunda a domingo seguintes) e inclua a seção 'Pauta da próxima semana'." ;;
  *) EXTRA="Dia comum: só a agenda de hoje." ;;
esac

PROMPT="Você monta a pauta diária do escritório Torres & Viana para o Dr. Alex. Hoje é $HOJE (fuso America/Fortaleza).
1. Leia o arquivo dados/pautas/$HOJE.md: é o extrato do ADVBOX (prazos fatais, tarefas, pauta da semana).
2. Consulte o Google Agenda (calendário principal) com mcp__claude_ai_Google_Calendar__list_events para o dia de hoje. $EXTRA
3. Escreva um e-mail em português, objetivo, sem emoji, nesta ordem:
   a) PRAZOS FATAIS DE HOJE: todos, sem omitir nenhum, com processo, cliente e responsável; marque como concluído só o que o extrato disser "CONCLUÍDA por todos"; quem "já concluiu a parte dele" não encerra o prazo.
   b) AGENDA DE HOJE: compromissos do Google Agenda com horário.
   c) SUAS TAREFAS DE HOJE (Dr. Alex).
   d) PRAZOS FATAIS DOS PRÓXIMOS 7 DIAS.
   e) Só se for segunda ou sexta: PAUTA DA SEMANA (ou DA PRÓXIMA SEMANA) unindo audiências, perícias e reuniões do ADVBOX e do Google Agenda, em ordem de data e hora, sem duplicar o mesmo compromisso; e em seguida os prazos fatais dessa semana.
   f) Equipe: só o número de tarefas da equipe no dia.
   Não invente nada: se uma seção estiver vazia, escreva 'Nenhum'.
4. Envie com mcp__claude_ai_Gmail__send_message para $DESTINO, assunto 'Pauta $(date +%d/%m/%Y) - N prazo(s) fatal(is) hoje' (troque N pelo número; na segunda acrescente ' + pauta da semana', na sexta ' + pauta da próxima semana').
Não faça nenhuma outra ação além de ler, consultar a agenda e enviar esse e-mail."

"$CLAUDE" -p "$PROMPT" \
  --allowedTools "Read,ToolSearch,mcp__claude_ai_Google_Calendar__list_events,mcp__claude_ai_Gmail__send_message" \
  --max-turns 20 && touch "dados/pautas/.feito-$HOJE"
echo "=== fim $(date) ==="
