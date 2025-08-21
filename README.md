# 🤖 Multi-Bot Chat Application

A Streamlit-based web application that provides specialized AI chatbots for different domains, including a data analysis bot with visualization capabilities.

## 🚀 Features

### 🤖 Specialized Bots
- **Doctor Bot**: Medical assistant providing health, medical conditions, treatments, and wellness information
- **Digital Marketer Bot**: Expert in SEO, SEM, content marketing, social media marketing, email marketing, and digital strategies
- **Data Analysis Bot**: Advanced data analytics with SQL querying, visualization, and predictive analysis capabilities

### 💬 Chat Interface
- Interactive chat interface with message history
- Real-time conversation with AI bots
- Customizable chat bubbles with user/bot icons
- Session management for multiple conversations

### 📊 Data Analysis Features
- SQL query execution on datasets
- Dynamic plot generation (bar, line, scatter, pie charts)
- Statistical analysis and insights
- Data processing functions (min, max, median, mode, etc.)

## 🏗️ Project Structure

```
bots/
├── app/
│   ├── constants.py          # Bot prompts and configuration
│   ├── models/
│   │   ├── base.py          # Base LLM class with conversation memory
│   │   └── agents.py        # LangGraph agent implementation
│   ├── modules/
│   │   ├── math.py          # Mathematical operations
│   │   └── visualizations.py # Plot generation utilities
│   └── pages/
│       └── chat_window.py   # Chat interface components
├── static/
│   ├── styles.css           # Custom CSS styling
│   ├── icons/
│   │   ├── bot.png          # Bot icon
│   │   └── user.png         # User icon
│   ├── doc.jpg              # Doctor bot image
│   └── marketting.jpg       # Digital marketer bot image
├── main.py                  # Main Streamlit application
├── requirements.txt         # Python dependencies
└── commands.txt            # Run commands
```

## 🛠️ Technology Stack

- **Frontend**: Streamlit
- **AI/ML**: OpenAI GPT-3.5-turbo, LangChain
- **Workflow**: LangGraph
- **Data Processing**: Pandas
- **Visualization**: Plotly/Streamlit charts

## 📋 Prerequisites

- Python 3.8+
- OpenAI API key
- Required Python packages (see requirements.txt)

## 🚀 Installation & Setup

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd bots
   ```

2. **Create and activate virtual environment**
   ```bash
   python -m venv env
   source env/bin/activate  # On Windows: env\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up OpenAI API key**
   Create a `.streamlit/secrets.toml` file:
   ```toml
   open_ai_key = "your-openai-api-key-here"
   ```

5. **Run the application**
   ```bash
   streamlit run main.py --server.fileWatcherType none
   ```

## 🎯 Usage

### Navigation
The application has a sidebar navigation with two main sections:
- **Bots**: Choose from specialized AI assistants
- **Chat with Data**: Advanced data analysis capabilities

### Using Specialized Bots
1. Select "Bots" from the navigation
2. Click on a bot image (Doctor or Digital Marketer)
3. Start chatting with the specialized assistant
4. Use the "Close" button to return to bot selection

### Data Analysis Features
1. Select "Chat with Data" from the navigation
2. Upload or connect to your dataset
3. Ask questions in natural language
4. The bot will:
   - Execute SQL queries
   - Generate visualizations
   - Provide statistical insights
   - Process data as requested
