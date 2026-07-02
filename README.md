# SHL Assessment Recommendation API

## Overview

This project recommends SHL assessments using FastAPI and Google's Gemini API.

## Features

- SHL assessment recommendations
- Conversational interface
- Assessment comparison
- Clarification for vague requests
- Health endpoint

## Endpoints

### GET /health

Returns:

```json
{
  "status": "ok"
}
```

### POST /chat

Accepts:

```json
{
  "messages": [
    {
      "role": "user",
      "content": "..."
    }
  ]
}
```

Returns recommendations in JSON format.

## Tech Stack

- Python
- FastAPI
- Google Gemini
- SHL Product Catalog JSON

## Run

```bash
pip install -r requirements.txt
uvicorn app:app --reload
```