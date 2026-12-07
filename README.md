# opsh — Mini-shell en Python

`opsh` est un interpréteur de commandes (shell) écrit en Python, qui s'appuie **directement sur les appels système POSIX** (`fork`, `execvpe`, `waitpid`, `pipe`, `dup2`, `setpgid`, `tcsetpgrp`, `kill`, `signal`). Projet réalisé dans le cadre du cours de Systèmes d'exploitation.

## Fonctionnalités

| Catégorie | Support |
|---|---|
| Commandes externes | recherche dans `$PATH`, codes de retour (127 introuvable, 126 non exécutable) |
| Tubes | `cmd1 \| cmd2 \| cmd3` (n commandes) |
| Redirections | `<`, `>`, `>>`, `2>`, `2>>`, `2>&1` |
| Listes | `;`, `&&`, `\|\|` (avec court-circuit) |
| Arrière-plan | `cmd &`, `jobs`, `fg [%n]`, `bg [%n]` |
| Job control | Ctrl-C (interrompt le job), Ctrl-Z (suspend), le shell survit |
| Expansions | `$VAR`, `${VAR}`, `$?`, `$$`, `~`, globbing `* ? [..]` |
| Quoting | `'...'`, `"..."`, `\x`, commentaires `#`, continuation si guillemet non fermé |
| Builtins | `cd` (`cd -`), `pwd`, `echo [-n]`, `exit [n]`, `export`, `unset`, `jobs`, `fg`, `bg`, `history`, `type`, `source`/`.`, `help` |
| Confort | historique (flèches), complétion Tab, prompt coloré avec dernier code d'erreur |

## Prérequis

- Linux ou macOS (nécessite `fork`, donc **pas Windows natif** ; sous Windows utiliser WSL)
- Python ≥ 3.8, aucune dépendance externe

## Exécution

```bash
cd code
python3 -m opsh                  # mode interactif
python3 -m opsh -c "ls | wc -l"  # une commande
python3 -m opsh demo.sh          # un script
```

Exemple de session :

```
opsh:~$ ls | grep py | wc -l
opsh:~$ sleep 100        # puis Ctrl-Z  ->  [1]+ Stopped  sleep 100
opsh:~$ bg ; jobs ; fg
opsh:~$ cat < in.txt | sort > out.txt 2> err.txt
opsh:~$ false || echo "fallback" ; echo $?
```

## Tests

```bash
cd code
python3 -m unittest discover -v tests     # 23 tests (~14 s)
```

Les tests couvrent le lexer, le parser, l'exécution réelle (tubes, redirections, variables, globbing, `&&`/`||`) et le **job control dans un pseudo-terminal** (Ctrl-Z, `bg`, `fg`, Ctrl-C).

## Structure

```
code/
├── opsh/
│   ├── __main__.py   # point d'entrée + REPL (readline, prompt, Tab)
│   ├── lexer.py      # texte -> jetons (gère les quotes)
│   ├── parser.py     # jetons -> AST (pipelines, redirections, &&, ||, ;, &)
│   ├── expand.py     # ~, $VAR, $?, globbing
│   ├── shell.py      # état, fork/exec/pipe/dup2, attente, job control, signaux
│   ├── builtins.py   # commandes internes
│   └── jobs.py       # table des jobs
├── tests/test_opsh.py
└── demo.sh           # script de démonstration non interactif
```

## Limites connues (volontaires)

Pas de `if/for/while`, de fonctions, de substitution `$(...)`, de here-documents, d'alias, ni de *word splitting* sur les variables non quotées. Ce sont des pistes d'extension naturelles.

## Livrables

- `code/` — code source commenté
- `report.pdf` — rapport (approche, difficultés, résultats, liens avec le cours)
- `demo.mp4` — vidéo de démonstration (voir `DEMO_SCRIPT.md` pour le déroulé)
- `PRESENTATION_15MIN.md` — plan de la présentation orale
