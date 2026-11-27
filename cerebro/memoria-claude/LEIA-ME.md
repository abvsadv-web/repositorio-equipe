# Memória do Claude Code

Cópia da memória do Claude Code (o que ele lembra entre sessões).

Na outra máquina, depois do `git pull`, copie para a pasta de memória do Claude
(o nome é o caminho do repositório com `/` trocado por `-`):

```
mkdir -p ~/.claude/projects/-Applications-automacoes-automa-es/memory
cp cerebro/memoria-claude/*.md ~/.claude/projects/-Applications-automacoes-automa-es/memory/
rm ~/.claude/projects/-Applications-automacoes-automa-es/memory/LEIA-ME.md
```

Tokens e senhas não estão aqui: ficam em `config/.env`, fora do GitHub.
