# AI Engineering Portfolio

Hands-on projects as I learn to build, evaluate, and deploy NLP and language-model applications. This repository records working code, experiments, and what I learned; project results will be added only after I run and measure them.

## Start here

The first example runs a pretrained sentiment classifier locally on CPU. It is an inference example, not a model I trained.

```bash
git clone https://github.com/TGbadebo02/ai-engineering-portfolio.git
cd ai-engineering-portfolio
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python examples/first_inference.py
```

The first run downloads model files from Hugging Face. A MacBook CPU is enough for this small example; downloads and inference may take a little time.

## Projects and learning path

| Area | Current status | Next step |
| --- | --- | --- |
| Pretrained model inference | Starter example included | Compare predictions on tricky inputs |
| Text classification | Planned | Fine-tune a small transformer on MRPC and report accuracy/F1 |
| Model serving | Planned | Expose a tested model through a small API |

For each project, I plan to include a problem statement, dataset and model choices, reproducible commands, evaluation, limitations, and what I would improve. My [concept notes](notes/concepts.md) capture the basics I am learning.

## Responsible repository habits

Do not commit API keys, `.env` files, downloaded datasets, or model checkpoints. The starter example uses a public model and needs no API key.
