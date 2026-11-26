#!/usr/bin/env python3
"""Tabnesia — Invent a Word We Need entry."""

ENTRY = {
    "word": "Tabnesia",
    "pronunciation": "tab-NEE-zee-uh",
    "part_of_speech": "noun",
    "etymology": "tab + amnesia",
    "definition": "The sudden loss of purpose that strikes the moment a new browser tab finishes loading: you know you opened it for a reason, but the reason is gone.",
    "examples": [
        "I opened a tab to check the train times, then sat staring at a blank search page in full tabnesia.",
        "Tabnesia struck again — I had twelve tabs open and no idea which one I actually needed.",
    ],
    "usage": "Uncountable noun; informal. Use it for the blank moment after opening a tab, a link, or an app, not for general forgetfulness.",
}


def main():
    print(ENTRY["word"])
    print(f"{ENTRY['part_of_speech']} · {ENTRY['pronunciation']}")
    print(f"Etymology: {ENTRY['etymology']}")
    print(f"Definition: {ENTRY['definition']}")
    for example in ENTRY["examples"]:
        print(f"Example: {example}")
    print(f"Usage: {ENTRY['usage']}")
    print("Tabnesia — a word we need.")


if __name__ == "__main__":
    main()
