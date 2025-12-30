# Tic-Tac-Toe – QA Automation Project

UI automation tests for a Tic-Tac-Toe web application using Playwright (Python) and pytest.

## Project Overview

This project demonstrates end-to-end UI testing of a Tic-Tac-Toe game, covering:

- Input validation scenarios
- Game flow logic (win and draw states)
- UI state enforcement (disabled board before valid input)

## Tech Stack

- Python
- Playwright (sync API)
- pytest

## Prerequisites

- Node.js (for running the Tic-Tac-Toe app)
- Python 3.9+
- The Tic-Tac-Toe app running locally at:
  http://localhost:5173

## Start the Application

In a separate terminal, run:
npm run dev

## Setup

Create and activate a virtual environment:
python -m venv venv
source venv/Scripts/activate

Install dependencies:
pip install -r requirements.txt
playwright install

## Running Tests

Run all tests:
pytest

Run in quiet mode:
pytest -q

Run a specific test file:
pytest tests/test_game_flow.py

## Notes

- Tests assume the application is already running locally.
- Playwright automatically waits for UI elements to be ready.
