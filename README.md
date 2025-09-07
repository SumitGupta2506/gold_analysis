# 🏆 Gold Price Analysis

A simple and clean gold price analysis tool that provides insights into gold price trends, patterns, and statistics.

## 🚀 Quick Start

### Option 1: Command Line Analysis
```bash
python analysis.py
```

### Option 2: Web Dashboard
```bash
python server.py
```
Then open http://localhost:5000 in your browser.

## 📊 Features

- **Comprehensive Analysis**: Monthly, yearly, and weekly price trends
- **Statistical Insights**: Min, max, mean, median prices and volumes
- **Top Price Tracking**: Highest and lowest price records
- **Price Trend Analysis**: Overall price change and percentage
- **Web Dashboard**: Beautiful, responsive web interface
- **API Endpoints**: JSON data access for integration

## 📁 Project Structure

```
gold-price-analysis/
├── data/
│   └── gold_data.csv          # Gold price dataset
├── analysis.py                # Command-line analysis tool
├── server.py                  # Web server with dashboard
├── requirements.txt           # Python dependencies
└── README.md                  # This file
```

## 🔧 Installation

1. **Clone or download** this project
2. **Install dependencies** (optional - for web server):
   ```bash
   pip install -r requirements.txt
   ```
3. **Ensure data file exists**: `data/gold_data.csv`

## 📈 Usage

### Command Line Analysis
Run the analysis script to see detailed statistics in your terminal:
```bash
python analysis.py
```

### Web Dashboard
Start the web server for an interactive dashboard:
```bash
python server.py
```
- **Main Dashboard**: http://localhost:5000
- **API Data**: http://localhost:5000/api/analysis
- **Raw Data**: http://localhost:5000/api/data

## 📊 Analysis Output

The tool provides:
- **Basic Statistics**: Total records, date range, price/volume ranges
- **Monthly Analysis**: Best and worst performing months
- **Yearly Analysis**: Best and worst performing years  
- **Weekly Analysis**: Best performing weeks within months
- **Price Trends**: Overall price change and percentage
- **Top Records**: Highest and lowest price records

## 🛠️ Technical Details

- **Language**: Python 3.6+
- **Dependencies**: Uses only built-in libraries for core analysis
- **Web Framework**: Flask (optional, for web dashboard)
- **Data Format**: CSV with Date, Price, Volume columns
- **Date Format**: DD-MM-YYYY

## 📝 Data Format

The CSV file should contain:
- `Date`: Date in DD-MM-YYYY format
- `Price`: Gold price value
- `Volume`: Trading volume

## 🔄 Updates

To refresh data:
- **Command Line**: Re-run `python analysis.py`
- **Web Dashboard**: Click the "Refresh Data" button or reload the page

## 📞 Support

This is a simple, self-contained tool. All analysis is performed using Python's built-in libraries, making it easy to run without complex dependencies.

---

**Note**: The web dashboard requires Flask. For command-line analysis only, no additional dependencies are needed.
