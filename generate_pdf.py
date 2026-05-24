"""
Script to generate the project report PDF using fpdf2.
Run this to create Project_Report.pdf
"""
from fpdf import FPDF
import os

class ProjectReport(FPDF):
    def header(self):
        # no header text on pages
        self.ln(5)

    def footer(self):
        self.set_y(-15)
        self.set_font('Helvetica', 'I', 8)
        self.set_text_color(150, 150, 150)
        self.cell(0, 10, f'Page {self.page_no()}/{{nb}}', align='C')

    def chapter_title(self, title):
        self.set_font('Helvetica', 'B', 16)
        self.set_text_color(26, 26, 46)
        self.ln(5)
        self.cell(0, 10, title)
        self.ln(8)

    def section_title(self, title):
        self.set_font('Helvetica', 'B', 13)
        self.set_text_color(15, 52, 96)
        self.ln(3)
        self.cell(0, 8, title)
        self.ln(6)

    def body_text(self, text):
        self.set_font('Helvetica', '', 11)
        self.set_text_color(51, 51, 51)
        self.multi_cell(0, 6, text)
        self.ln(2)

    def bullet_point(self, text, indent=15):
        self.set_font('Helvetica', '', 11)
        self.set_text_color(51, 51, 51)
        x = self.get_x()
        self.cell(indent, 6, '')
        self.set_font('Helvetica', '', 11)
        self.cell(5, 6, '-')
        self.multi_cell(0, 6, f' {text}')
        self.ln(1)

    def bold_text(self, label, text):
        self.set_font('Helvetica', 'B', 11)
        self.set_text_color(26, 26, 46)
        self.cell(self.get_string_width(label) + 2, 6, label)
        self.set_font('Helvetica', '', 11)
        self.set_text_color(51, 51, 51)
        self.multi_cell(0, 6, text)
        self.ln(1)

    def code_block(self, text):
        self.set_font('Courier', '', 8)
        self.set_fill_color(248, 248, 248)
        self.set_draw_color(220, 220, 220)
        self.set_text_color(51, 51, 51)
        x = self.get_x()
        y = self.get_y()
        lines = text.split('\n')
        block_height = len(lines) * 4.5 + 6
        if y + block_height > 270:
            self.add_page()
            y = self.get_y()
        self.rect(10, y, 190, block_height)
        self.set_xy(13, y + 3)
        for line in lines:
            self.cell(0, 4.5, line)
            self.ln(4.5)
            self.set_x(13)
        self.ln(4)

    def table_row(self, cols, widths, is_header=False):
        if is_header:
            self.set_font('Helvetica', 'B', 10)
            self.set_fill_color(22, 33, 62)
            self.set_text_color(255, 255, 255)
        else:
            self.set_font('Helvetica', '', 10)
            self.set_text_color(51, 51, 51)
            self.set_fill_color(249, 249, 249)

        for i, col in enumerate(cols):
            self.cell(widths[i], 8, str(col), border=1, fill=True)
        self.ln()
        self.set_text_color(51, 51, 51)


pdf = ProjectReport()
pdf.alias_nb_pages()
pdf.set_auto_page_break(auto=True, margin=20)
pdf.add_page()

# Title Page
pdf.ln(30)
pdf.set_font('Helvetica', 'B', 32)
pdf.set_text_color(22, 33, 62)
pdf.cell(0, 15, 'Travel Planner AI', align='C')
pdf.ln(15)
pdf.set_font('Helvetica', '', 18)
pdf.set_text_color(80, 80, 80)
pdf.cell(0, 10, 'Virtual Travel Assistant', align='C')
pdf.ln(15)
pdf.set_draw_color(22, 33, 62)
pdf.set_line_width(1)
pdf.line(60, pdf.get_y(), 150, pdf.get_y())
pdf.set_line_width(0.2)
pdf.ln(20)
pdf.set_font('Helvetica', '', 12)
pdf.set_text_color(100, 100, 100)
pdf.cell(0, 8, 'Powered by Google Gemini 2.5 Flash', align='C')
pdf.ln(8)
pdf.cell(0, 8, 'with Function Calling', align='C')

# Section 1: Project Objectives
pdf.add_page()
pdf.chapter_title('1. Project Objectives')
pdf.body_text('The goal of this project was to build an AI-powered virtual travel planner chatbot that helps users plan their vacations. The chatbot uses Google Gemini\'s function calling feature to interact with external tools and provide data-driven travel recommendations.')
pdf.ln(2)
pdf.section_title('Key Objectives')
pdf.bullet_point('Build a conversational AI assistant using LLM function calling')
pdf.bullet_point('Help users find hotels, create itineraries, check weather, and estimate budgets')
pdf.bullet_point('Support multiple currencies with focus on USD to INR conversion for Indian travelers')
pdf.bullet_point('Demonstrate how LLMs can be augmented with external tools and APIs')
pdf.bullet_point('Create a user-friendly, interactive chat experience')

# Section 2: System Design
pdf.chapter_title('2. System Design & Architecture')
pdf.section_title('2.1 High-Level Architecture')
pdf.body_text('The system follows a tool-augmented LLM architecture where the Gemini model acts as an intelligent orchestrator, deciding when and which tools to call based on the user\'s query.')

arch_text = """User Query --> Gemini LLM --> Function Calling Engine
                                    |
          +-----------+-------------+-------------+
          v           v             v             v
    Hotel Finder  Itinerary   Weather API   Attractions
                  Generator   (Open-Meteo)    Finder
          |                                       |
          v                                       v
    Budget Estimator                    Currency Converter
    (USD + INR)                         (7 currencies)"""
pdf.code_block(arch_text)

pdf.section_title('2.2 Workflow')
pdf.bullet_point('User Input: The user types a natural language query (e.g., "Plan a 5-day trip to Tokyo")')
pdf.bullet_point('Intent Analysis: Gemini LLM analyzes the query and determines which tools are needed')
pdf.bullet_point('Function Calling: Gemini generates structured function call requests with appropriate arguments')
pdf.bullet_point('Tool Execution: Our Python code executes the requested functions and retrieves data')
pdf.bullet_point('Result Processing: Function results are sent back to Gemini')
pdf.bullet_point('Response Generation: Gemini crafts a conversational, helpful response using the data')
pdf.bullet_point('Multi-turn: The process repeats, with Gemini retaining conversation context')

pdf.section_title('2.3 Components')
widths = [45, 55, 90]
pdf.table_row(['Component', 'Purpose', 'Data Source'], widths, is_header=True)
pdf.table_row(['Hotel Finder', 'Find top 5 hotels', 'Local knowledge base'], widths)
pdf.table_row(['Weather Checker', '7-day forecast', 'Open-Meteo API (live)'], widths)
pdf.table_row(['Attractions Finder', 'Top attractions with tips', 'Local knowledge base'], widths)
pdf.table_row(['Itinerary Generator', 'Day-by-day schedule', 'Algorithm + knowledge base'], widths)
pdf.table_row(['Budget Estimator', 'Cost breakdown (USD+INR)', 'Calculated from data'], widths)
pdf.table_row(['Currency Converter', 'Convert 7 currencies', 'Exchange rate table'], widths)

# Section 3: AI Model (continues on same page, no forced page break)
pdf.chapter_title('3. AI Model Used')
pdf.section_title('Model: Google Gemini 2.5 Flash')
pdf.bullet_point('Why Gemini? It supports native function calling, is fast for conversational tasks, and integrates well with the Google Generative AI Python SDK')
pdf.bullet_point('Why Flash over Pro? Flash is faster and more cost-effective. Function calling works equally well, and response speed matters more for a chatbot')
pdf.bullet_point('SDK: google-generativeai Python package')
pdf.bullet_point('Function Calling: Used Gemini\'s built-in Tool and FunctionDeclaration classes to register 6 custom tools')

pdf.section_title('How Function Calling Works')
pdf.body_text('Function calling allows the LLM to interact with external tools instead of just generating text. Here\'s the process:')
pdf.bullet_point('We define functions with names, descriptions, and parameter schemas')
pdf.bullet_point('These are registered as "tools" when creating the Gemini model')
pdf.bullet_point('When a user asks a question, Gemini decides if it needs to call a tool')
pdf.bullet_point('If yes, it outputs a structured JSON with the function name and arguments')
pdf.bullet_point('Our code catches this, executes the function, and returns results')
pdf.bullet_point('Gemini uses those results to generate a final response')
pdf.ln(2)
pdf.body_text('This is powerful because the LLM can now access real-time data (like weather) and structured databases (like hotel info) instead of relying only on its training data.')

# Section 4: Data Sources
pdf.chapter_title('4. Data Sources')
widths2 = [50, 45, 95]
pdf.table_row(['Source', 'Type', 'Purpose'], widths2, is_header=True)
pdf.table_row(['Travel Database', 'Local (Python dict)', 'Hotels, attractions, costs for 6 destinations'], widths2)
pdf.table_row(['Open-Meteo API', 'External API (free)', 'Real-time weather forecasts'], widths2)
pdf.table_row(['Exchange Rates', 'Local (hardcoded)', 'USD, INR, EUR, GBP, JPY, AED, IDR'], widths2)
pdf.ln(3)
pdf.section_title('Destinations Covered')
pdf.body_text('Paris (France), Tokyo (Japan), New York (USA), London (UK), Dubai (UAE), Bali (Indonesia)')
pdf.body_text('Each destination includes 5 hotels, 6-7 attractions, average daily costs, geographic coordinates, and best months to visit.')

# Section 5: Implementation
pdf.add_page()
pdf.chapter_title('5. Implementation Details')
pdf.section_title('5.1 Tool Functions (6 tools)')
pdf.bold_text('1. find_best_hotels(destination): ', 'Returns top 5 hotels sorted by rating, with prices in USD and INR')
pdf.bold_text('2. get_weather(destination): ', 'Calls Open-Meteo API for live 7-day forecast, includes best months')
pdf.bold_text('3. get_attractions(destination): ', 'Returns attractions with fees (USD + INR), time, and tips')
pdf.bold_text('4. get_itinerary(destination, num_days): ', 'Day-by-day schedule with meals and travel time')
pdf.bold_text('5. estimate_budget(destination, num_days, budget_level): ', 'Total cost in USD and INR for budget/medium/luxury')
pdf.bold_text('6. convert_currency(amount, from, to): ', 'Converts between 7 currencies using cross-rate calculation')

pdf.section_title('5.2 Function Call Handler')
pdf.body_text('The handler manages the bridge between Gemini\'s function call requests and our Python functions. It maps function names to callables, extracts arguments, handles multiple function calls in a single response (loop with safety limit of 5), and returns structured results back to Gemini.')

pdf.section_title('5.3 Chat Interface')
pdf.body_text('Two modes are available:')
pdf.bullet_point('Demo mode: Pre-written queries demonstrating different capabilities (6 demos)')
pdf.bullet_point('Interactive mode: Free-form chat where users can type anything')

pdf.section_title('5.4 Currency Support')
pdf.body_text('All monetary values are shown in both USD and INR (1 USD = approx. Rs.85.5). The currency converter supports 7 currencies commonly used by travelers: USD, INR, EUR, GBP, JPY, AED, IDR.')

# Section 6: Design Decisions
pdf.chapter_title('6. Key Design Decisions')
pdf.bold_text('1. Gemini over OpenAI: ', 'Chose Gemini because it\'s free with existing subscription, has excellent function calling support, and the Python SDK is well-documented.')
pdf.ln(1)
pdf.bold_text('2. Local knowledge base: ', 'Used a curated local database instead of calling TripAdvisor/Booking.com APIs. This keeps the project self-contained and avoids API costs.')
pdf.ln(1)
pdf.bold_text('3. Open-Meteo for weather: ', 'Selected because it\'s free, requires no API key, and provides detailed forecasts. Perfect for a student project.')
pdf.ln(1)
pdf.bold_text('4. Dual currency display: ', 'Added INR alongside USD since many travelers plan budgets in their local currency. This also gave us an extra tool to demonstrate function calling.')
pdf.ln(1)
pdf.bold_text('5. Multi-turn chat: ', 'Used Gemini\'s chat session to maintain conversation context, allowing natural follow-up questions.')
pdf.ln(1)
pdf.bold_text('6. Safety limit: ', 'Added max_iterations=5 guard on the function calling loop to prevent infinite loops.')

# Section 7: Challenges
pdf.add_page()
pdf.chapter_title('7. Challenges Faced')

pdf.section_title('Challenge 1: Multiple Simultaneous Function Calls')
pdf.bold_text('Problem: ', 'When a user asks for a "complete trip plan," Gemini might try to call 3-4 functions in a single response.')
pdf.bold_text('Solution: ', 'Built a loop that processes all function calls, sends all results back, and repeats until Gemini provides a text response.')
pdf.ln(2)

pdf.section_title('Challenge 2: Weather API Response Parsing')
pdf.bold_text('Problem: ', 'Open-Meteo returns weather conditions as numeric codes instead of readable descriptions.')
pdf.bold_text('Solution: ', 'Created a mapping dictionary that converts weather codes to human-readable strings.')
pdf.ln(2)

pdf.section_title('Challenge 3: Itinerary Time Management')
pdf.bold_text('Problem: ', 'Initially the itinerary generator packed too many attractions into a single day.')
pdf.bold_text('Solution: ', 'Added time tracking per day (10-hour budget), travel time buffers (+1 hour), and automatic meal breaks.')
pdf.ln(2)

pdf.section_title('Challenge 4: Currency Conversion')
pdf.bold_text('Problem: ', 'Exchange rates change daily, but using a paid forex API seemed excessive.')
pdf.bold_text('Solution: ', 'Used approximate hardcoded rates with clear notes. In production, would use a live API.')
pdf.ln(2)

pdf.section_title('Challenge 5: Conversation Context')
pdf.bold_text('Problem: ', 'Users expect follow-ups like "book a hotel there" without repeating the city name.')
pdf.bold_text('Solution: ', 'Gemini\'s chat session maintains context automatically, so follow-ups work naturally.')

# Section 8: Future Improvements
pdf.chapter_title('8. Possible Future Improvements')
pdf.bullet_point('Add more destinations (currently 6, could expand to 20+)')
pdf.bullet_point('Integrate with real hotel booking APIs (Booking.com, Agoda)')
pdf.bullet_point('Add flight search using Skyscanner API')
pdf.bullet_point('Use live exchange rates from a forex API')
pdf.bullet_point('Add image generation for destination previews')
pdf.bullet_point('Export itineraries to PDF')
pdf.bullet_point('Add user preference learning (budget, travel style, interests)')

# Section 9: Conclusion
pdf.chapter_title('9. Conclusion')
pdf.body_text('This project demonstrates how LLM function calling can be used to build a practical, useful AI application. By combining Google Gemini\'s language understanding with custom tools for hotel search, weather forecasting, itinerary generation, budget estimation, and currency conversion, the Travel Planner AI provides a comprehensive travel planning experience.')
pdf.ln(2)
pdf.body_text('The chatbot successfully addresses real-world needs: users can discover hotels, plan day-by-day itineraries, check weather conditions, estimate costs in their local currency (INR), and have natural multi-turn conversations - all through a simple chat interface.')
pdf.ln(2)
pdf.body_text('The function calling paradigm proves that LLMs are most powerful not as standalone text generators, but as intelligent orchestrators that can leverage external tools and data sources to deliver actionable, data-driven insights.')

# Save
output_path = '/Users/akhileshmeena/Desktop/travel ai/Project_Report.pdf'
pdf.output(output_path)
print(f"PDF created successfully at: {output_path}")
print(f"File size: {os.path.getsize(output_path) / 1024:.1f} KB")
print(f"Pages: {pdf.page_no()}")
