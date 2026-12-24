# AI IT Support Assistant

A bilingual English/Arabic IT support assistant that answers questions from a trusted knowledge base, cites its source, and escalates to a human engineer when no reliable answer is found.

## Features

- Bilingual English and Arabic knowledge base
- Retrieval from Markdown support articles
- Source citation for every answer
- Escalation when confidence is low
- FastAPI REST API with interactive documentation
- Automated tests
- Docker support

## Knowledge Base

The assistant currently covers password reset, VPN, printer, network, Outlook, slow computer performance, and cloud access issues.

## Run Locally

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m uvicorn app.api:app --reload