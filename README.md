# Feeda_Tool_API

A lightweight **FastAPI-based backend** that intelligently filters and serves **apps, agents, or GPT-like resources** based on detected **intent** and **categories**, with built-in support for **preview limiting** to reduce token usage for LLMs.

This project is designed to be **LLM-friendly**, production-safe, and frontend-compatible.


## Features

* Intent-aware filtering (apps / agents / gpts)
* Category-based filtering (supports **multiple categories**)
* Returns first 7 results to save tokens

## Parameters
* type (agent,apps,gpts)
* category (default=None)

## Category Filtering

* Both **category** and **type** are lists

To minimize LLM token usage:

* If no category is provided → return only first 7 items
* If category is provided → return all matched items


## 📦 Installation

```bash
pip install -r requirements.txt
```

```bash
uvicorn app.main:app --reload
```
