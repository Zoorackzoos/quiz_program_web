#!/usr/bin/env python3
"""
Choice Placement Scrambler
-------------------------
A separate utility for shuffling the choices array used by the CSCE 469 quiz app.

Usage:
  1. Run: python choice_placement_scrambler.py
  2. Paste either:
       - the JSON array from a question's "choices": [ ... ]
       - or an object containing a "choices" property
  3. Press Enter, then Ctrl+Z and Enter on Windows (Ctrl+D on macOS/Linux).
  4. Copy the shuffled JSON output back into your question.

The script changes only the order of choices. It preserves every label and value.
It does not edit your question bank or the quiz app.
"""

import json
import random
import sys
from pathlib import Path

from sympy.codegen.ast import continue_

"""
# Optional: paste a choices array here instead of entering it when the script runs.
# Example:
# CHOICES = [
#     {"label": "Choice one", "value": "Choice one"},
#     {"label": "Choice two", "value": "Choice two"}
# ]
# having the CHOICES be the main avenue of input was kinda a shit idea
"""
CHOICES = \
    [

    ]


def get_choices(
        tab_amount_get_choices="\t",
        show_prints_get_choices=True,
        json_file_path_get_choices=None,
        choices_variable=None
):
    if show_prints_get_choices:
        print(tab_amount_get_choices,"get_choices")
        tab_amount_get_choices += "\t"

    if json_file_path_get_choices is not None:

        print(tab_amount_get_choices,"json_file_path was not None")
        print(tab_amount_get_choices,"json_file_path =", json_file_path_get_choices)

        exit(403)

        #idk why it thinks this is sql. it's not
        """
        with open(json_file_path_get_choices, "r", encoding="utf-8") as file:
            data = json.load(file)

        questions = data["questions"]
        for question in questions:
            print(question)
        """

    else:
        print(tab_amount_get_choices,"json_file_path was None")
        print(tab_amount_get_choices,"json_file_path =", json_file_path_get_choices)

        if choices_variable is None:
            choices_variable = CHOICES

        if choices_variable:
            return choices_variable

        print("Paste a JSON choices array (or an object containing a 'choices' key),")
        print("then finish input with Ctrl+Z and Enter on Windows or Ctrl+D on macOS/Linux.")

        raw = sys.stdin.read().strip()
        if not raw:
            raw = sys.stdin.read().strip()

        if not raw:
            raise ValueError("No JSON input was provided.")

        data = json.loads(raw)

        # Accept either the choices array itself or a question-like object.
        if isinstance(data, dict) and "choices" in data:
            data = data["choices"]

        if not isinstance(data, list):
            raise ValueError("Input must be a JSON array or an object with a 'choices' array.")

        for index, choice in enumerate(data):
            if not isinstance(choice, dict) or "label" not in choice or "value" not in choice:
                raise ValueError(
                    f"Choice at position {index} must be an object with 'label' and 'value' keys."
                )

        return data


def main(
        tab_amount_main="\t",
        show_prints_main=True,
        json_file_path_main=None
):
    if show_prints_main:
        print(tab_amount_main, "main")
        tab_amount_main += "\t"

    if json_file_path_main is not None:
        if show_prints_main:
            print(tab_amount_main,"main --> json_file_path_main was not None")

        print(tab_amount_main,"reading...")
        with open(json_file_path_main, "r", encoding="utf-8") as file:
            data = json.load(file)

        print(tab_amount_main,"shuffling...")
        for i in range(len(data["questions"])):
            print(tab_amount_main,data["questions"][i])
            try:
                #you don't need a assignment ig
                random.shuffle(data["questions"][i]["choices"])
            except KeyError:
                print(tab_amount_main+"\t","KeyError so most likely ran into a text input. not shuffling.")

        print(tab_amount_main,"writing...")
        with open(json_file_path_main, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4)

    else:
        if show_prints_main:
            print(tab_amount_main,"main --> json_file_path_main was  None")

        choices = get_choices(
            tab_amount_get_choices=tab_amount_main,
            show_prints_get_choices=show_prints_main,
            json_file_path_get_choices=json_file_path_main
        )

        # Shuffle a copy so the original input data is not modified in memory.
        shuffled = list(choices)
        random.shuffle(shuffled)

        print(json.dumps(shuffled, indent=2, ensure_ascii=False))

if __name__ == "__main__":
    tab_amount = ""
    show_prints = True

    if show_prints:
        print(tab_amount,"program started")
        tab_amount += "\t"

    path_to_json_file = (
        Path(__file__).resolve().parents[1]
        / "modules"
        / "csce-469-midterm-practice.json"
    )
    if path_to_json_file.is_file():
        print(tab_amount,"found the file. continuing.")
    else:
        print(tab_amount,"couldn't find file")
        print(tab_amount,"path =\n",path_to_json_file)
        exit(404)

    try:
        main(
            tab_amount_main=tab_amount,
            show_prints_main=show_prints,
            json_file_path_main=path_to_json_file
        )
    except (json.JSONDecodeError, ValueError) as error:
        print(f"src/choice_placement_scrambler.py --> if __name__ == \"__main__\" --> Input error: {error}", file=sys.stderr)
        sys.exit(1)

    if show_prints:
        print(tab_amount,"program ended")
