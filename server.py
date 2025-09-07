#!/usr/bin/env python3
"""
Gold Price Analysis - Web Server
A simple Flask web server for gold price analysis dashboard.
"""

from flask import Flask, render_template_string, jsonify
from analysis import load_data, analyze_data
import os

app = Flask(__name__)

# Load data once at startup
print("🔄 Loading gold price data...")
gold_data = load_data()
analysis_results = analyze_data(gold_data)
print("✅ Data loaded and analyzed successfully!")


@app.route('/')
def dashboard():
    """Serve the main dashboard."""
    return render_template_string('''
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Gold Price Analysis Dashboard</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            padding: 20px;
        }

        .container {
            max-width: 1200px;
            margin: 0 auto;
            background: white;
            border-radius: 20px;
            box-shadow: 0 20px 40px rgba(0,0,0,0.1);
            overflow: hidden;
        }

        .header {
            background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
            color: white;
            padding: 30px;
            text-align: center;
        }

        .header h1 {
            font-size: 2.5em;
            margin-bottom: 10px;
            text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
        }

        .header p {
            font-size: 1.2em;
            opacity: 0.9;
        }

        .stats-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 20px;
            padding: 30px;
            background: #f8f9fa;
        }

        .stat-card {
            background: white;
            padding: 20px;
            border-radius: 15px;
            box-shadow: 0 5px 15px rgba(0,0,0,0.1);
            text-align: center;
            transition: transform 0.3s ease;
        }

        .stat-card:hover {
            transform: translateY(-5px);
        }

        .stat-card h3 {
            color: #333;
            margin-bottom: 10px;
            font-size: 1em;
        }

        .stat-card .value {
            font-size: 1.8em;
            font-weight: bold;
            color: #e74c3c;
            margin-bottom: 5px;
        }

        .stat-card .label {
            color: #666;
            font-size: 0.9em;
        }

        .analysis-section {
            padding: 30px;
        }

        .section-title {
            font-size: 1.8em;
            color: #333;
            margin-bottom: 20px;
            text-align: center;
            border-bottom: 3px solid #e74c3c;
            padding-bottom: 10px;
        }

        .analysis-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
            gap: 20px;
            margin-top: 20px;
        }

        .analysis-card {
            background: white;
            border-radius: 15px;
            padding: 20px;
            box-shadow: 0 5px 15px rgba(0,0,0,0.1);
            border-left: 5px solid #e74c3c;
        }

        .analysis-card h3 {
            color: #333;
            margin-bottom: 15px;
            font-size: 1.2em;
        }

        .analysis-item {
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding: 8px 0;
            border-bottom: 1px solid #eee;
        }

        .analysis-item:last-child {
            border-bottom: none;
        }

        .analysis-item .label {
            color: #666;
            font-weight: 500;
        }

        .analysis-item .value {
            color: #e74c3c;
            font-weight: bold;
        }

        .price-list {
            background: #f8f9fa;
            border-radius: 10px;
            padding: 15px;
            margin-top: 15px;
        }

        .price-item {
            display: flex;
            justify-content: space-between;
            padding: 5px 0;
            border-bottom: 1px solid #ddd;
            font-size: 0.9em;
        }

        .price-item:last-child {
            border-bottom: none;
        }

        .price-item .rank {
            color: #e74c3c;
            font-weight: bold;
            width: 20px;
        }

        .price-item .price {
            color: #333;
            font-weight: bold;
        }

        .price-item .date {
            color: #666;
        }

        .trend-indicator {
            display: inline-block;
            padding: 3px 8px;
            border-radius: 15px;
            font-size: 0.7em;
            font-weight: bold;
            margin-left: 8px;
        }

        .trend-up {
            background: #d4edda;
            color: #155724;
        }

        .trend-down {
            background: #f8d7da;
            color: #721c24;
        }

        .footer {
            background: #333;
            color: white;
            text-align: center;
            padding: 20px;
            font-size: 0.9em;
        }

        .refresh-btn {
            background: #e74c3c;
            color: white;
            border: none;
            padding: 10px 20px;
            border-radius: 25px;
            cursor: pointer;
            font-size: 1em;
            margin: 10px;
            transition: background 0.3s ease;
        }

        .refresh-btn:hover {
            background: #c0392b;
        }

        @media (max-width: 768px) {
            .stats-grid {
                grid-template-columns: 1fr;
            }
            
            .analysis-grid {
                grid-template-columns: 1fr;
            }
            
            .header h1 {
                font-size: 2em;
            }
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🏆 Gold Price Analysis Dashboard</h1>
            <p>Real-time analysis of gold price trends and patterns</p>
            <button class="refresh-btn" onclick="refreshData()">🔄 Refresh Data</button>
        </div>

        <div class="stats-grid">
            <div class="stat-card">
                <h3>Total Records</h3>
                <div class="value">{{ analysis.total_records | default(0) | int | format_number }}</div>
                <div class="label">Data points</div>
            </div>
            <div class="stat-card">
                <h3>Date Range</h3>
                <div class="value">{{ analysis.date_range.start[:4] if analysis.date_range else 'N/A' }} - {{ analysis.date_range.end[:4] if analysis.date_range else 'N/A' }}</div>
                <div class="label">Years covered</div>
            </div>
            <div class="stat-card">
                <h3>Price Range</h3>
                <div class="value">${{ "%.0f"|format(analysis.price_stats.min) if analysis.price_stats else 'N/A' }} - ${{ "%.0f"|format(analysis.price_stats.max) if analysis.price_stats else 'N/A' }}</div>
                <div class="label">Low to high</div>
            </div>
            <div class="stat-card">
                <h3>Average Price</h3>
                <div class="value">${{ "%.2f"|format(analysis.price_stats.mean) if analysis.price_stats else 'N/A' }}</div>
                <div class="label">Mean price</div>
            </div>
            <div class="stat-card">
                <h3>Total Change</h3>
                <div class="value">{{ "+%.2f"|format(analysis.trend.change_percent) if analysis.trend else 'N/A' }}%</div>
                <div class="label">Price change</div>
            </div>
            <div class="stat-card">
                <h3>Average Volume</h3>
                <div class="value">{{ "%.2f"|format(analysis.volume_stats.mean) if analysis.volume_stats else 'N/A' }}</div>
                <div class="label">Trading volume</div>
            </div>
        </div>

        <div class="analysis-section">
            <h2 class="section-title">📊 Analysis Results</h2>
            <div class="analysis-grid">
                <div class="analysis-card">
                    <h3>📅 Monthly Analysis</h3>
                    <div class="analysis-item">
                        <span class="label">Highest Average:</span>
                        <span class="value">{{ analysis.monthly.highest.month if analysis.monthly else 'N/A' }} (${{ "%.2f"|format(analysis.monthly.highest.price) if analysis.monthly else 'N/A' }}) <span class="trend-indicator trend-up">Peak</span></span>
                    </div>
                    <div class="analysis-item">
                        <span class="label">Lowest Average:</span>
                        <span class="value">{{ analysis.monthly.lowest.month if analysis.monthly else 'N/A' }} (${{ "%.2f"|format(analysis.monthly.lowest.price) if analysis.monthly else 'N/A' }}) <span class="trend-indicator trend-down">Low</span></span>
                    </div>
                </div>

                <div class="analysis-card">
                    <h3>📈 Yearly Analysis</h3>
                    <div class="analysis-item">
                        <span class="label">Best Year:</span>
                        <span class="value">{{ analysis.yearly.highest.year if analysis.yearly else 'N/A' }} (${{ "%.2f"|format(analysis.yearly.highest.price) if analysis.yearly else 'N/A' }}) <span class="trend-indicator trend-up">Record</span></span>
                    </div>
                    <div class="analysis-item">
                        <span class="label">Lowest Year:</span>
                        <span class="value">{{ analysis.yearly.lowest.year if analysis.yearly else 'N/A' }} (${{ "%.2f"|format(analysis.yearly.lowest.price) if analysis.yearly else 'N/A' }}) <span class="trend-indicator trend-down">Base</span></span>
                    </div>
                </div>

                <div class="analysis-card">
                    <h3>📈 Highest Prices</h3>
                    <div class="price-list">
                        {% for item in analysis.top_prices.highest[:5] %}
                        <div class="price-item">
                            <span class="rank">{{ loop.index }}.</span>
                            <span class="price">${{ "%.2f"|format(item.price) }}</span>
                            <span class="date">{{ item.date.strftime('%Y-%m-%d') }}</span>
                        </div>
                        {% endfor %}
                    </div>
                </div>

                <div class="analysis-card">
                    <h3>📉 Lowest Prices</h3>
                    <div class="price-list">
                        {% for item in analysis.top_prices.lowest[:5] %}
                        <div class="price-item">
                            <span class="rank">{{ loop.index }}.</span>
                            <span class="price">${{ "%.2f"|format(item.price) }}</span>
                            <span class="date">{{ item.date.strftime('%Y-%m-%d') }}</span>
                        </div>
                        {% endfor %}
                    </div>
                </div>
            </div>
        </div>

        <div class="footer">
            <p>Gold Price Analysis Dashboard | Powered by Flask</p>
            <p>Data refreshed automatically | Total Records: {{ analysis.total_records | default(0) | int | format_number }}</p>
        </div>
    </div>

    <script>
        function refreshData() {
            location.reload();
        }
    </script>
</body>
</html>
    ''', analysis=analysis_results)


@app.route('/api/analysis')
def get_analysis():
    """API endpoint to get analysis results as JSON."""
    return jsonify(analysis_results)


@app.route('/api/data')
def get_data():
    """API endpoint to get raw data as JSON."""
    return jsonify(gold_data)


if __name__ == '__main__':
    print("🚀 Starting Gold Price Analysis Server...")
    print("📊 Data loaded successfully!")
    print(f"📈 Total records: {len(gold_data)}")
    print("🌐 Server will be available at: http://localhost:5000")
    print("📱 Dashboard: http://localhost:5000")
    print("🔌 API endpoints:")
    print("   - GET /api/analysis - Get analysis results")
    print("   - GET /api/data - Get raw data")
    print("\nPress Ctrl+C to stop the server")
    
    app.run(debug=True, host='0.0.0.0', port=5000)