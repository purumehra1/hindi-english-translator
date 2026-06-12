# 🪔 Hindi ⇄ English Translator & Learning Studio

A fully **offline** Streamlit app for translating, transliterating, and learning
Hindi. There are **no API keys and no network calls** — everything runs from a
built-in, curated bilingual dataset, so it works anywhere Python does.

## Features

The app has five sections:

1. **🔁 Translator** — Look up words and short phrases in either direction
   (English → Hindi or Hindi → English). Handles exact, substring, and fuzzy
   matches, and shows Devanagari script + roman pronunciation.
2. **💬 Phrasebook** — Ready-made phrases grouped by real situations
   (greetings, getting around, shopping, dining, emergencies).
3. **✍️ Transliterate** — Best-effort Devanagari → Roman (Hinglish)
   transliteration, plus a Hindi numerals converter and a 0–20 number-words
   reference.
4. **🎓 Learn & Quiz** — Flashcards (filterable by category, with reveal /
   next / shuffle) and a self-scoring multiple-choice vocabulary quiz.
5. **📖 Dictionary** — Search and filter the entire built-in lexicon, and
   download it as CSV.

## Data

All content is embedded in app.py:

- ~90 curated dictionary entries across categories (greetings, people, verbs,
  food, places, time, nature, adjectives, feelings, colours).
- 25+ situational phrases.
- Hindi digit and number-word tables.

The transliteration engine is a lightweight, rule-based Devanagari to Roman
mapper intended as a learning aid (not a production-grade transliterator).

## Quick start

    # 1. (optional) create a virtual environment
    python -m venv .venv && source .venv/bin/activate

    # 2. install dependencies
    pip install -r requirements.txt

    # 3. run the app
    streamlit run app.py

Then open the URL Streamlit prints (usually http://localhost:8501).

## Requirements

- Python 3.9+
- streamlit, pandas (see requirements.txt)

## Notes

- This is an educational tool. The dictionary covers common vocabulary; it is
  not exhaustive and does not do full sentence translation.
- Contributions are easy: add tuples to the DICTIONARY list or entries to the
  PHRASEBOOK dict in app.py.
