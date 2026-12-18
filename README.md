# ContactEase | Python address book

[View notebook](contactease.ipynb) · [Open in Colab](https://colab.research.google.com/github/matteocasella98/contactease-python/blob/main/contactease.ipynb)

A menu-driven address book with JSON persistence. The Italian interface supports adding, editing, finding, deleting and listing contacts. The program uses only the Python standard library.

## Try it with fictional data

1. Choose **1** to add a contact. Use a letters-only name and ten digits for the phone number. Numbers are stored as strings to preserve leading zeros.
2. Choose **3** to search by part of a name or an exact phone number. Choose **5** to list entries.
3. Use **2** to edit or **4** to delete a contact. Choose **0** to exit. Restart in the same directory to see saved changes.

## Storage and design

`Contatto` represents one entry. `GestoreContatti` handles the collection, validation and file operations. The application reads `rubrica.json` on startup if present and writes changes in the working directory.

Use a fresh directory and fictional contacts. The JSON file is plaintext and excluded from Git. Colab storage can disappear when the runtime resets. The validation rules exclude international formats and some real names.

## Run locally

From the repository directory, use Python 3 in a fresh virtual environment.

```bash
python contactease.py
```

In Colab, run the cells in order. The original comments and examples are in Italian. The standalone script runs the same code as the notebook.

Matteo Casella · ProfessionAI coursework · AI Engineering track
