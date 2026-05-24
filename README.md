# Travel Planner AI

A conversational travel-planner assistant that uses an LLM's **function-calling** capability to plan trips with real, data-driven recommendations — hotels, itineraries, weather, attractions, and budgets.

## How it works

```
User query ──► Gemini LLM (intent) ──► decides which tool to call
                                            │
        ┌───────────┬───────────┬──────────┼──────────┬───────────┐
        ▼           ▼           ▼           ▼          ▼           ▼
     Hotel      Itinerary    Weather   Attractions  Budget    Currency
     Finder     Generator    Checker     Finder    Estimator  Converter
```

1. The user types a natural-language request (e.g. *"Plan a 5-day trip to Tokyo"*).
2. Gemini analyses intent and emits structured function-call requests.
3. Python executes the requested tools and returns the data.
4. Gemini composes a conversational, grounded response.
5. Context is retained across turns for multi-step planning.

Includes multi-currency support with a focus on **USD → INR** conversion for Indian travellers.

## Tech

Python, Google Gemini (function calling), Jupyter Notebook

## Files

| File | Description |
|---|---|
| `Travel_Planner_AI_Bhavesh_Meena.ipynb` | Full implementation: tool definitions + chat loop |
| `Project_Report.md` / `Project_Report.html` | Detailed design write-up |
| `generate_pdf.py` | Report-generation helper |
