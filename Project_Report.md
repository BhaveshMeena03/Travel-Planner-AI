# Travel Planner AI - Project Report
---

## 1. Project Objectives

The goal of this project was to build an AI-powered virtual travel planner chatbot that helps users plan their vacations. The chatbot uses Google Gemini's **function calling** feature to interact with external tools and provide data-driven travel recommendations.

### Key objectives:
- Build a conversational AI assistant using LLM function calling
- Help users find hotels, create itineraries, check weather, and estimate budgets
- Support multiple currencies with focus on USD to INR conversion for Indian travelers
- Demonstrate how LLMs can be augmented with external tools and APIs
- Create a user-friendly, interactive chat experience

---

## 2. System Design & Architecture

### 2.1 High-Level Architecture

```
┌─────────────┐     ┌──────────────────┐     ┌─────────────────────┐
│   User       │────▶│   Gemini LLM     │────▶│  Function Calling   │
│  (Query)     │     │  (Understands     │     │  (Decides which     │
│              │◀────│   intent)         │◀────│   tool to use)      │
└─────────────┘     └──────────────────┘     └─────────┬───────────┘
                                                        │
                    ┌───────────────┬───────────────┬────┴──────────┐
                    ▼               ▼               ▼               ▼
             ┌────────────┐  ┌────────────┐  ┌────────────┐  ┌────────────┐
             │   Hotel    │  │  Itinerary │  │  Weather   │  │ Attractions│
             │   Finder   │  │  Generator │  │  Checker   │  │   Finder   │
             └────────────┘  └────────────┘  └────────────┘  └────────────┘
                    │                                               │
                    ▼                                               ▼
             ┌────────────┐                                  ┌────────────┐
             │  Budget    │                                  │  Currency  │
             │ Estimator  │                                  │ Converter  │
             └────────────┘                                  └────────────┘
```

### 2.2 Workflow

1. **User Input**: The user types a natural language query (e.g., "Plan a 5-day trip to Tokyo")
2. **Intent Analysis**: Gemini LLM analyzes the query and determines which tools are needed
3. **Function Calling**: Gemini generates structured function call requests with appropriate arguments
4. **Tool Execution**: Our Python code executes the requested functions and retrieves data
5. **Result Processing**: Function results are sent back to Gemini
6. **Response Generation**: Gemini crafts a conversational, helpful response using the data
7. **Multi-turn**: The process repeats, with Gemini retaining conversation context

### 2.3 Components

| Component | Purpose | Data Source |
|-----------|---------|-------------|
| Hotel Finder | Find top 5 hotels with ratings and prices | Local knowledge base |
| Weather Checker | 7-day weather forecast | Open-Meteo API (live) |
| Attractions Finder | Top attractions with tips and fees | Local knowledge base |
| Itinerary Generator | Day-by-day travel schedule | Algorithm + knowledge base |
| Budget Estimator | Trip cost breakdown (USD + INR) | Calculated from hotel/food/transport data |
| Currency Converter | Convert between 7 currencies | Exchange rate table |

---

## 3. AI Model Used

### Model: Google Gemini 2.0 Flash

- **Why Gemini?**: It supports native function calling, is fast for conversational tasks, and integrates well with the Google Generative AI Python SDK
- **Why Flash over Pro?**: Flash is faster and more cost-effective for this use case. Function calling works equally well on both models, and for a travel chatbot, response speed matters more than maximum reasoning depth
- **SDK**: `google-generativeai` Python package
- **Function Calling**: Used Gemini's built-in `Tool` and `FunctionDeclaration` classes to register 6 custom tools

### How Function Calling Works

Function calling allows the LLM to interact with external tools instead of just generating text. Here's the process:

1. We define functions with names, descriptions, and parameter schemas
2. These are registered as "tools" when creating the Gemini model
3. When a user asks a question, Gemini decides if it needs to call a tool
4. If yes, it outputs a structured JSON with the function name and arguments
5. Our code catches this, executes the function, and returns results
6. Gemini uses those results to generate a final response

This is powerful because the LLM can now access real-time data (like weather) and structured databases (like hotel info) instead of relying only on its training data.

---

## 4. Data Sources

| Source | Type | Purpose |
|--------|------|---------|
| Custom Travel Database | Local (Python dict) | Hotels, attractions, costs for 6 destinations |
| Open-Meteo API | External API (free) | Real-time weather forecasts |
| Exchange Rate Table | Local (hardcoded) | Currency conversion (USD, INR, EUR, GBP, JPY, AED, IDR) |

### Destinations Covered
- Paris, France
- Tokyo, Japan
- New York, USA
- London, UK
- Dubai, UAE
- Bali, Indonesia

Each destination includes 5 hotels, 6-7 attractions, average daily costs, geographic coordinates, and best months to visit.

---

## 5. Implementation Details

### 5.1 Tool Functions

**6 tools** were implemented:

1. **find_best_hotels(destination)**: Returns top 5 hotels sorted by rating, with prices in both USD and INR
2. **get_weather(destination)**: Calls Open-Meteo API for live 7-day forecast, includes best months to visit
3. **get_attractions(destination)**: Returns attractions with entry fees (USD + INR), time needed, and insider tips
4. **get_itinerary(destination, num_days)**: Generates day-by-day schedule distributing attractions, meals, and free time
5. **estimate_budget(destination, num_days, budget_level)**: Calculates total trip cost with breakdown in both USD and INR for budget/medium/luxury tiers
6. **convert_currency(amount, from_currency, to_currency)**: Converts between 7 currencies using cross-rate calculation

### 5.2 Function Call Handler

The handler manages the bridge between Gemini's function call requests and our Python functions:
- Maps function names to callable Python functions
- Extracts and passes arguments
- Handles multiple function calls in a single response (loop with safety limit)
- Returns structured results back to Gemini

### 5.3 Chat Interface

Two modes are available:
- **Demo mode**: Pre-written queries demonstrating different capabilities
- **Interactive mode**: Free-form chat where users can type anything

### 5.4 Currency Support

All monetary values are shown in both USD and INR (1 USD ≈ ₹85.5). The currency converter supports 7 currencies commonly used by travelers: USD, INR, EUR, GBP, JPY, AED, IDR.

---

## 6. Key Design Decisions

1. **Gemini over OpenAI**: Chose Gemini because it's free with existing subscription, has excellent function calling support, and the Python SDK is well-documented

2. **Local knowledge base over APIs**: Used a curated local database instead of calling TripAdvisor/Booking.com APIs. This keeps the project self-contained, avoids API costs, and ensures consistent demo results

3. **Open-Meteo for weather**: Selected this API specifically because it's free, requires no API key, and provides detailed forecasts. Perfect for a student project

4. **Dual currency display**: Added INR alongside USD throughout the project since many travelers plan budgets in their local currency. This also gave us an extra tool to demonstrate function calling

5. **Multi-turn chat support**: Used Gemini's chat session to maintain conversation context, allowing natural follow-up questions

6. **Safety limit on function calling loop**: Added a max_iterations=5 guard to prevent infinite loops if Gemini keeps requesting function calls

---

## 7. Challenges Faced

### Challenge 1: Handling Multiple Simultaneous Function Calls
**Problem**: When a user asks for a "complete trip plan," Gemini might try to call 3-4 functions (hotels, itinerary, budget, weather) in a single response.
**Solution**: Built a loop in the function handler that processes all function calls in a response, sends all results back, and repeats until Gemini provides a text response.

### Challenge 2: Weather API Response Parsing
**Problem**: Open-Meteo returns weather conditions as numeric codes (0, 1, 2, 3...) instead of readable descriptions.
**Solution**: Created a mapping dictionary that converts weather codes to human-readable strings like "Clear sky," "Partly cloudy," etc.

### Challenge 3: Itinerary Time Management
**Problem**: Initially, the itinerary generator would pack too many attractions into a single day, making it unrealistic.
**Solution**: Added time tracking per day (10-hour budget), accounted for travel time between places (+1 hour buffer), and inserted meal breaks automatically.

### Challenge 4: Currency Conversion Accuracy
**Problem**: Exchange rates change daily, but using a paid forex API seemed excessive for this project.
**Solution**: Used approximate hardcoded rates with a clear note that rates are approximate. In a production app, this would be replaced with a live API.

### Challenge 5: Conversation Context Retention
**Problem**: Users expect to say "book a hotel there" after asking about Paris, without repeating the city name.
**Solution**: Gemini's chat session automatically maintains context, so follow-up questions work naturally without extra code.

---

## 8. Lessons Learned

1. **Function calling transforms LLMs**: Instead of just generating text from training data, function calling lets LLMs access real-time data and perform actual computations. This is a game-changer for building practical AI applications.

2. **Schema design matters**: The quality of function descriptions and parameter schemas directly impacts how well the LLM uses the tools. Clear, specific descriptions lead to better function call decisions.

3. **Error handling is crucial**: External APIs can fail, user inputs can be unexpected. Building robust error handling (try/except, fallback messages) makes the chatbot much more reliable.

4. **Simple architecture can be powerful**: Even with a local database and one external API, the chatbot provides genuinely useful travel planning help. You don't always need complex infrastructure.

5. **Dual currency support adds real value**: A small feature like showing INR alongside USD makes the tool significantly more useful for Indian travelers. Small UX touches matter.

---

## 9. Possible Future Improvements

- Add more destinations (currently 6, could expand to 20+)
- Integrate with real hotel booking APIs (Booking.com, Agoda)
- Add flight search using Skyscanner API
- Use live exchange rates from a forex API
- Add image generation for destination previews
- Export itineraries to PDF
- Add user preference learning (budget, travel style, interests)
- Compare multiple destinations side by side

---

## 10. Conclusion

This project demonstrates how LLM function calling can be used to build a practical, useful AI application. By combining Google Gemini's language understanding with custom tools for hotel search, weather forecasting, itinerary generation, budget estimation, and currency conversion, the Travel Planner AI provides a comprehensive travel planning experience.

The chatbot successfully addresses real-world needs: users can discover hotels, plan day-by-day itineraries, check weather conditions, estimate costs in their local currency (INR), and have natural multi-turn conversations — all through a simple chat interface.

The function calling paradigm proves that LLMs are most powerful not as standalone text generators, but as intelligent orchestrators that can leverage external tools and data sources to deliver actionable, data-driven insights.
