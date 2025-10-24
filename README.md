# 📊 S&P 500 Dashboard

A Streamlit web application that visualizes key S&P 500 index metrics including moving averages, daily percentage changes, volatility, and cumulative returns. The project demonstrates Python-based data processing and interactive dashboards using Streamlit, Plotly, and Pandas — containerized with Docker for easy deployment.

## 🚀 Getting Started

Follow these steps to set up and run the app locally.

### 1️⃣ Clone the Project
git clone https://github.com/<your-username>/sp500-dashboard.git
cd sp500-dashboard

### 2️⃣ Create and Activate a Virtual Environment
# macOS / Linux
python3 -m venv .venv
source .venv/bin/activate

# Windows (PowerShell)
python -m venv .venv
.venv\Scripts\Activate.ps1

### 3️⃣ Install Dependencies
pip install -r requirements.txt

### 4️⃣ Run the Streamlit App
streamlit run app.py

Once running, open [http://localhost:8501](http://localhost:8501) in your browser.

## 🐶 Ticker Selection
The app includes an autocomplete text input for selecting stocks. Start typing a company name or ticker (e.g., "AP" for Apple) and it will suggest matching S&P 500 companies.

## 🐳 Running with Docker (Optional)

You can also run the S&P 500 Dashboard inside a Docker container for a consistent environment.

### 1️⃣ Build the Docker Image
docker build -t sp500-dashboard .

### 2️⃣ Run the Container
docker run -p 8501:8501 sp500-dashboard

Then visit [http://localhost:8501](http://localhost:8501) to view your dashboard.

### 3️⃣ Stop the Container
docker ps
docker stop <container_id>

## 📁 Project Structure
sp500-dashboard/
├── app.py                  # Main Streamlit application
├── data_exploration.py     # Data fetching and analysis logic
├── requirements.txt        # Python dependencies
├── Dockerfile              # Docker configuration for containerization
├── .dockerignore           # Files to exclude from Docker image
└── README.md               # Project documentation

## 📊 Features
- Fetches and visualizes daily S&P 500 index data
- Calculates and displays:
  - 30-day and 90-day moving averages
  - Daily percentage changes
  - 30-day volatility (%)
  - Cumulative return over time
- Interactive Plotly chart with dual axes
- Clean, user-friendly Streamlit interface
- Autocomplete ticker selection for all S&P 500 companies

## 🧩 Tech Stack
- Python 3.11+
- Streamlit — for the interactive UI
- Pandas / NumPy — for data manipulation
- Plotly — for rich data visualization
- Requests — for fetching live S&P 500 tickers
- Docker — for containerization and deployment

## 🧑‍💻 Author
James Trotter  
Macclesfield, UK  
SEO Manager • Aspiring Data Engineer  
Python | Docker | Streamlit | Data Engineering

## 🪪 License
This project is open-source.

## 🧭 Next Steps
- Test ticker autocomplete and live S&P 500 fetching
- Finalize your Dockerfile
- Test docker build and docker run
- Push the project to GitHub
- Optionally deploy via Streamlit Cloud or Docker Hub
