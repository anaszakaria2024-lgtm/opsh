#!/usr/bin/env python3
"""
opsh - Mini-shell pédagogique en Python.

Fonctionnalités :
- commandes internes : cd, pwd, help, history, clear et exit ;
- exécution de programmes externes ;
- guillemets et arguments avec espaces grâce à shlex ;
- redirections simples : >, >> et < ;
- gestion des erreurs et historique de session.

Ce mini-shell est volontairement limité : il ne cherche pas à remplacer Bash.
"""

from __future__ import annotations

import os
import shlex
import subprocess
import sys
from pathlib import Path
from typing import TextIO


class MiniShell:
    """Interpréteur de commandes minimal."""

    BUILTINS = {"cd", "pwd", "help", "history", "clear", "exit"}

    def __init__(self) -> None:
        self.history: list[str] = []
        self.running = True

    def prompt(self) -> str:
        """Construit l'invite avec le répertoire courant."""
        try:
            current_dir = Path.cwd()
        except OSError:
            current_dir = Path(".")
        return f"opsh:{current_dir}$ "

    def run(self) -> None:
        """Boucle principale de lecture et d'exécution."""
        print("Bienvenue dans opsh. Tapez 'help' pour afficher les commandes.")
        while self.running:
            try:
                line = input(self.prompt())
            except EOFError:
                print()  # Ctrl+D
                break
            except KeyboardInterrupt:
                print("\nInterruption : utilisez 'exit' pour quitter.")
                continue

            self.execute_line(line)

        print("Fermeture de opsh.")

    def execute_line(self, line: str) -> None:
        """Analyse une ligne puis lance la commande correspondante."""
        line = line.strip()
        if not line:
            return

        self.history.append(line)

        try:
            tokens = shlex.split(line, posix=True)
        except ValueError as error:
            print(f"opsh: erreur de syntaxe : {error}", file=sys.stderr)
            return

        if not tokens:
            return

        # Les redirections sont extraites avant l'exécution.
        try:
            args, stdin_path, stdout_path, append = self.parse_redirections(tokens)
        except ValueError as error:
            print(f"opsh: {error}", file=sys.stderr)
            return

        if not args:
            print("opsh: aucune commande à exécuter", file=sys.stderr)
            return

        command = args[0]

        # Les commandes internes sont exécutées dans le processus Python.
        # Cela est indispensable pour que cd modifie le répertoire du shell.
        if command in self.BUILTINS:
            if stdin_path or stdout_path:
                print("opsh: redirections non disponibles pour les commandes internes",
                      file=sys.stderr)
                return
            self.run_builtin(args)
        else:
            self.run_external(args, stdin_path, stdout_path, append)

    @staticmethod
    def parse_redirections(tokens: list[str]) -> tuple[list[str], str | None, str | None, bool]:
        """Extrait <, > et >>. Retourne commande, entrée, sortie et mode ajout."""
        args: list[str] = []
        stdin_path = None
        stdout_path = None
        append = False
        i = 0

        while i < len(tokens):
            token = tokens[i]
            if token in ("<", ">", ">>"):
                if i + 1 >= len(tokens):
                    raise ValueError(f"il manque un fichier après '{token}'")
                filename = tokens[i + 1]
                if filename in ("<", ">", ">>"):
                    raise ValueError(f"nom de fichier invalide après '{token}'")
                if token == "<":
                    if stdin_path is not None:
                        raise ValueError("plusieurs redirections d'entrée")
                    stdin_path = filename
                else:
                    if stdout_path is not None:
                        raise ValueError("plusieurs redirections de sortie")
                    stdout_path = filename
                    append = token == ">>"
                i += 2
            else:
                args.append(token)
                i += 1

        return args, stdin_path, stdout_path, append

    def run_builtin(self, args: list[str]) -> None:
        """Exécute une commande interne."""
        command = args[0]

        if command == "cd":
            destination = args[1] if len(args) > 1 else os.path.expanduser("~")
            destination = os.path.expanduser(destination)
            try:
                os.chdir(destination)
            except OSError as error:
                print(f"opsh: cd: {error}", file=sys.stderr)

        elif command == "pwd":
            print(Path.cwd())

        elif command == "help":
            print(
                "Commandes internes :\n"
                "  cd [dossier]   changer de répertoire\n"
                "  pwd            afficher le répertoire courant\n"
                "  history        afficher l'historique de la session\n"
                "  clear          nettoyer le terminal\n"
                "  help           afficher cette aide\n"
                "  exit           quitter opsh\n\n"
                "Commandes externes : ls, echo, python, etc. (selon le système)\n"
                "Redirections : commande < fichier, commande > fichier, commande >> fichier"
            )

        elif command == "history":
            for number, entry in enumerate(self.history, start=1):
                print(f"{number:>4}  {entry}")

        elif command == "clear":
            # Séquence ANSI : fonctionne dans la plupart des terminaux modernes.
            print("\033[2J\033[H", end="")

        elif command == "exit":
            if len(args) > 1:
                print("opsh: exit ne prend pas d'argument dans cette version",
                      file=sys.stderr)
                return
            self.running = False

    @staticmethod
    def run_external(
        args: list[str],
        stdin_path: str | None,
        stdout_path: str | None,
        append: bool,
    ) -> None:
        """Lance un programme externe sans passer par un shell système."""
        input_file: TextIO | None = None
        output_file: TextIO | None = None

        try:
            if stdin_path:
                input_file = open(stdin_path, "r", encoding="utf-8")
            if stdout_path:
                mode = "a" if append else "w"
                output_file = open(stdout_path, mode, encoding="utf-8")

            # shell=False évite d'interpréter la ligne comme du code shell.
            completed = subprocess.run(
                args,
                stdin=input_file,
                stdout=output_file,
                check=False,
            )
            if completed.returncode != 0:
                print(f"opsh: la commande s'est terminée avec le code {completed.returncode}",
                      file=sys.stderr)

        except FileNotFoundError:
            print(f"opsh: commande ou fichier introuvable : {args[0]}",
                  file=sys.stderr)
        except PermissionError as error:
            print(f"opsh: permission refusée : {error}", file=sys.stderr)
        except OSError as error:
            print(f"opsh: erreur système : {error}", file=sys.stderr)
        finally:
            if input_file:
                input_file.close()
            if output_file:
                output_file.close()


def main() -> None:
    """Point d'entrée du programme."""
    MiniShell().run()


if __name__ == "__main__":
    main()
