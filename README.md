# prompt-library

A standalone library of reusable prompt templates, with a small Python loader.

## Usage

Needs Python 3.9 or later, no extra packages.

```python
from loader import load

prompt = load("explain_concept", concept="recursion", level="beginner")
print(prompt)
```

Variables use `$name` syntax. A missing variable raises `KeyError`.

## Templates

| Name | Purpose | Variables |
|---|---|---|
| `bug_report` | Turn rough notes into a bug report | `notes` |
| `code_review` | Review a code change | `language`, `code` |
| `email_draft` | Draft a professional email | `tone`, `recipient`, `purpose` |
| `explain_concept` | Explain a concept at a chosen level | `concept`, `level` |
| `extract_json` | Extract fields as JSON | `fields`, `text` |
| `summarize` | Summarize a text for a given audience | `audience`, `max_points`, `text` |
| `unit_tests` | Write tests for a function | `framework`, `code` |
