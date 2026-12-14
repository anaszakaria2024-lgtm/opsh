# opsh — Mini-shell en Python

## 1. Présentation

`opsh` est un mini-interpréteur de commandes écrit en Python. Il reproduit une partie du fonctionnement d'un terminal : il lit une commande, l'analyse, puis exécute une commande interne ou lance un programme externe.

Le projet est pédagogique : son objectif est de comprendre les notions de système d'exploitation et d'interpréteur de commandes, pas de remplacer Bash ou PowerShell.

## 2. Fonctionnalités

### Commandes internes
- `cd [dossier]` : changer le répertoire courant ;
- `pwd` : afficher le répertoire courant ;
- `help` : afficher l'aide ;
- `history` : afficher les commandes de la session ;
- `clear` : nettoyer l'écran ;
- `exit` : quitter le mini-shell.

### Commandes externes
Les programmes présents dans le `PATH` peuvent être lancés, par exemple `ls`, `echo`, `python` ou `whoami` (selon le système).

### Redirections
- `commande < fichier` : lire l'entrée depuis un fichier ;
- `commande > fichier` : écrire dans un fichier en l'écrasant ;
- `commande >> fichier` : ajouter à la fin d'un fichier.

Les guillemets sont pris en charge pour regrouper les arguments contenant des espaces.

## 3. Prérequis

- Python 3.10 ou une version plus récente ;
- un terminal (Linux, macOS ou Windows) ;
- les commandes externes utilisées doivent être installées et accessibles dans le `PATH`.

Aucune bibliothèque externe n'est nécessaire.

## 4. Installation et exécution

### Sous Windows (lancement en double-cliquant)
Dans le dossier `code/`, double-cliquer sur `opsh.bat`. Python 3 doit être installé et la commande `python` doit être accessible dans le PATH.

### Depuis un terminal

Ouvrir un terminal dans le dossier du projet, puis :

```bash
cd code
python opsh.py
```

Sur certains systèmes, la commande peut être `python3 opsh.py`.

Pour lancer les tests :

```bash
python -m unittest -v
```

## 5. Exemples d'utilisation

```text
opsh:/home/etudiant$ help
opsh:/home/etudiant$ pwd
opsh:/home/etudiant$ cd Documents
opsh:/home/etudiant/Documents$ echo "Bonjour le monde"
opsh:/home/etudiant/Documents$ echo "rapport terminé" > resultat.txt
opsh:/home/etudiant/Documents$ echo "deuxième ligne" >> resultat.txt
opsh:/home/etudiant/Documents$ cat < resultat.txt
opsh:/home/etudiant/Documents$ history
opsh:/home/etudiant/Documents$ exit
```

Les exemples sont indicatifs : `ls`, `cat` et `whoami` sont notamment des commandes courantes sur Linux/macOS, mais leur disponibilité dépend du système.

## 6. Organisation

```text
opsh/
├── code/
│   ├── opsh.py
│   └── test_opsh.py
├── report.pdf
└── README.md
```

## 7. Limites connues

Cette version ne gère pas les pipelines (`|`), les jokers (`*`), les variables d'environnement développées comme dans Bash, les scripts shell, ni les redirections combinées complexes. Les redirections ne sont pas disponibles pour les commandes internes. Le comportement des commandes externes dépend du système d'exploitation.

## 8. Plan de présentation — 15 minutes maximum

| Temps | Partie | Contenu |
|---|---|---|
| 0:00–1:30 | Introduction | Problématique, objectif et définition d'un shell |
| 1:30–3:00 | Architecture | Boucle de lecture, analyse, dispatch interne/externe |
| 3:00–6:00 | Code | `shlex`, commandes internes, `subprocess.run` |
| 6:00–10:30 | Démonstration | `pwd`, `cd`, `help`, `echo`, redirections, `history` |
| 10:30–12:00 | Tests et difficultés | Tests unitaires, erreurs de syntaxe, fichiers absents |
| 12:00–14:00 | Liens avec le cours | processus, répertoire courant, E/S, interprétation de commandes |
| 14:00–15:00 | Conclusion | Bilan, limites et améliorations possibles |

**Conseil :** préparer à l'avance un dossier de démonstration contenant un fichier texte, et tester les commandes avant la présentation.
