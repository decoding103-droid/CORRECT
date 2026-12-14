
# CORRECT – AI Grammar Correction

CORRECT is an AI-powered grammar correction web application built using Python and Gradio.

<img width="1565" height="686" alt="WhatsApp Image 2026-12-14 at 8 59 26 PM" src="https://github.com/user-attachments/assets/f5f3f453-ed1f-4009-abe9-14f7b42ff9bf" />



It helps users improve their writing by correcting spelling mistakes, grammar errors, and common informal shortcuts.

## Features

- Spelling correction
- Grammar correction using CoEdIT-Base
- Correction of common informal words
- Output validation
- Notebook-inspired user interface

## Technologies Used

- Python
- Gradio
- PyTorch
- Hugging Face Transformers
- CoEdIT-Base
- pyspellchecker
- HTML and CSS

## How It Works

CORRECT uses a three-stage correction pipeline:

1. Spelling correction
2. AI-based grammar correction
3. Output validation

## Run Locally

Install the dependencies:

```bash
pip install -r requirements.txt
```

Start the application:

```bash
python app.py
```

## AI Model

This project uses [jbochi/coedit-base](https://huggingface.co/jbochi/coedit-base).

<img width="1600" height="852" alt="WhatsApp Image 2026-12-14 at 8 58 19 PM" src="https://github.com/user-attachments/assets/3545a478-2d6d-4e2c-b26d-51671a735d41" />


The model is used for grammar correction. It was not trained from scratch for this project.

## Project Status

Working prototype. Further improvements and testing are ongoing.

## Author

Anisha Pandit
