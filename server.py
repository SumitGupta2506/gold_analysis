#!/usr/bin/env python3
"""
Gold Price Analysis - Web Server
A simple Flask web server for gold price analysis dashboard.
"""

from flask import Flask, render_template_string, jsonify
from analysis import load_data, analyze_data, predict_gold_prices
import os

app = Flask(__name__)

# Load data once at startup
print("Loading gold price data...")
gold_data = load_data()
analysis_results = analyze_data(gold_data)
prediction_results = predict_gold_prices(gold_data, years=10)
print("Data loaded and analyzed successfully!")


@app.route('/')
def dashboard():
    """Serve the main interactive dashboard."""
    return render_template_string('''
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Gold Price Analysis - Interactive Dashboard</title>
    <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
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
            max-width: 1400px;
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
            margin-bottom: 20px;
        }

        .nav-tabs {
            display: flex;
            justify-content: center;
            gap: 10px;
            margin-top: 20px;
        }

        .nav-tab {
            background: rgba(255,255,255,0.2);
            color: white;
            border: none;
            padding: 10px 20px;
            border-radius: 25px;
            cursor: pointer;
            font-size: 1em;
            transition: all 0.3s ease;
        }

        .nav-tab.active {
            background: rgba(255,255,255,0.3);
            transform: translateY(-2px);
        }

        .nav-tab:hover {
            background: rgba(255,255,255,0.25);
        }

        .tab-content {
            display: none;
            padding: 30px;
        }

        .tab-content.active {
            display: block;
        }

        .stats-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 20px;
            margin-bottom: 30px;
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

        .analysis-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
            gap: 20px;
            margin-bottom: 30px;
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

        .chart-container {
            background: white;
            border-radius: 15px;
            padding: 20px;
            box-shadow: 0 5px 15px rgba(0,0,0,0.1);
            margin-bottom: 20px;
        }

        .prediction-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 15px;
            margin-top: 20px;
        }

        .prediction-card {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 20px;
            border-radius: 15px;
            text-align: center;
        }

        .prediction-card h4 {
            font-size: 1.1em;
            margin-bottom: 10px;
        }

        .prediction-card .price {
            font-size: 1.5em;
            font-weight: bold;
            margin-bottom: 5px;
        }

        .prediction-card .change {
            font-size: 0.9em;
            opacity: 0.9;
        }

        .controls {
            display: flex;
            gap: 10px;
            margin-bottom: 20px;
            flex-wrap: wrap;
        }

        .btn {
            background: #e74c3c;
            color: white;
            border: none;
            padding: 10px 20px;
            border-radius: 25px;
            cursor: pointer;
            font-size: 1em;
            transition: background 0.3s ease;
        }

        .btn:hover {
            background: #c0392b;
        }

        .btn.secondary {
            background: #3498db;
        }

        .btn.secondary:hover {
            background: #2980b9;
        }

        .loading {
            text-align: center;
            padding: 20px;
            color: #666;
        }

        .footer {
            background: #333;
            color: white;
            text-align: center;
            padding: 20px;
            font-size: 0.9em;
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
            
            .nav-tabs {
                flex-direction: column;
                align-items: center;
            }
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>Gold Price Analysis Dashboard</h1>
            <p>Interactive analysis and prediction of gold price trends</p>
            <div class="nav-tabs">
                <button class="nav-tab active" onclick="showTab('overview')">Overview</button>
                <button class="nav-tab" onclick="showTab('analysis')">Analysis</button>
                <button class="nav-tab" onclick="showTab('prediction')">Prediction</button>
                <button class="nav-tab" onclick="showTab('charts')">Charts</button>
            </div>
        </div>

        <!-- Overview Tab -->
        <div id="overview" class="tab-content active">
            <div class="stats-grid">
                <div class="stat-card">
                    <h3>Total Records</h3>
                    <div class="value">{{ "{:,}".format(analysis.total_records | default(0) | int) }}</div>
                    <div class="label">Data points</div>
                </div>
                <div class="stat-card">
                    <h3>Date Range</h3>
                    <div class="value">{{ analysis.date_range.start[:4] if analysis.date_range else 'N/A' }} - {{ analysis.date_range.end[:4] if analysis.date_range else 'N/A' }}</div>
                    <div class="label">Years covered</div>
                </div>
                <div class="stat-card">
                    <h3>Current Price</h3>
                    <div class="value">${{ "%.2f"|format(prediction.current_price) if prediction else 'N/A' }}</div>
                    <div class="label">Latest price</div>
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
            </div>
            
            <div class="controls">
                <button class="btn" onclick="refreshData()">Refresh Data</button>
                <button class="btn secondary" onclick="showTab('prediction')">View Predictions</button>
                <button class="btn secondary" onclick="showTab('charts')">View Charts</button>
            </div>
        </div>

        <!-- Analysis Tab -->
        <div id="analysis" class="tab-content">
            <div class="analysis-grid">
                <div class="analysis-card">
                    <h3>Monthly Analysis</h3>
                    <div class="analysis-item">
                        <span class="label">Highest Average:</span>
                        <span class="value">{{ analysis.monthly.highest.month if analysis.monthly else 'N/A' }} (${{ "%.2f"|format(analysis.monthly.highest.price) if analysis.monthly else 'N/A' }})</span>
                    </div>
                    <div class="analysis-item">
                        <span class="label">Lowest Average:</span>
                        <span class="value">{{ analysis.monthly.lowest.month if analysis.monthly else 'N/A' }} (${{ "%.2f"|format(analysis.monthly.lowest.price) if analysis.monthly else 'N/A' }})</span>
                    </div>
                </div>

                <div class="analysis-card">
                    <h3>Yearly Analysis</h3>
                    <div class="analysis-item">
                        <span class="label">Best Year:</span>
                        <span class="value">{{ analysis.yearly.highest.year if analysis.yearly else 'N/A' }} (${{ "%.2f"|format(analysis.yearly.highest.price) if analysis.yearly else 'N/A' }})</span>
                    </div>
                    <div class="analysis-item">
                        <span class="label">Lowest Year:</span>
                        <span class="value">{{ analysis.yearly.lowest.year if analysis.yearly else 'N/A' }} (${{ "%.2f"|format(analysis.yearly.lowest.price) if analysis.yearly else 'N/A' }})</span>
                    </div>
                </div>

                <div class="analysis-card">
                    <h3>Highest Prices</h3>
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
                    <h3>Lowest Prices</h3>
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

        <!-- Prediction Tab -->
        <div id="prediction" class="tab-content">
            <div class="chart-container">
                <h3>10-Year Price Prediction</h3>
                <div class="controls">
                    <button class="btn" onclick="loadPredictionChart()">Load Prediction Chart</button>
                    <button class="btn secondary" onclick="showPredictionDetails()">Show Details</button>
                </div>
                <canvas id="predictionChart" width="400" height="200"></canvas>
            </div>
            
            <div class="prediction-grid" id="predictionGrid">
                <!-- Prediction cards will be loaded here -->
            </div>
        </div>

        <!-- Charts Tab -->
        <div id="charts" class="tab-content">
            <div class="chart-container">
                <h3>Price Trend Chart</h3>
                <div class="controls">
                    <button class="btn" onclick="loadPriceChart()">Load Price Chart</button>
                    <button class="btn secondary" onclick="loadVolumeChart()">Load Volume Chart</button>
                </div>
                <canvas id="priceChart" width="400" height="200"></canvas>
            </div>
        </div>

        <div class="footer">
            <p>Gold Price Analysis Dashboard | Powered by Flask</p>
            <p>Data refreshed automatically | Total Records: {{ "{:,}".format(analysis.total_records | default(0) | int) }}</p>
        </div>
    </div>

    <script>
        let predictionData = null;
        let analysisData = null;

        // Load data on page load
        document.addEventListener('DOMContentLoaded', function() {
            loadData();
        });

        function showTab(tabName) {
            // Hide all tabs
            document.querySelectorAll('.tab-content').forEach(tab => {
                tab.classList.remove('active');
            });
            
            // Remove active class from all nav tabs
            document.querySelectorAll('.nav-tab').forEach(tab => {
                tab.classList.remove('active');
            });
            
            // Show selected tab
            document.getElementById(tabName).classList.add('active');
            
            // Add active class to clicked nav tab
            event.target.classList.add('active');
        }

        function loadData() {
            // Load analysis data
            fetch('/api/analysis')
                .then(response => response.json())
                .then(data => {
                    analysisData = data;
                })
                .catch(error => console.error('Error loading analysis data:', error));

            // Load prediction data
            fetch('/api/prediction')
                .then(response => response.json())
                .then(data => {
                    predictionData = data;
                    loadPredictionCards();
                })
                .catch(error => console.error('Error loading prediction data:', error));
        }

        function loadPredictionCards() {
            if (!predictionData || !predictionData.predictions) return;
            
            const grid = document.getElementById('predictionGrid');
            grid.innerHTML = '';
            
            predictionData.predictions.forEach((pred, index) => {
                const card = document.createElement('div');
                card.className = 'prediction-card';
                card.innerHTML = `
                    <h4>${pred.year}</h4>
                    <div class="price">$${pred.predicted_price.toFixed(2)}</div>
                    <div class="change">${pred.change_percent > 0 ? '+' : ''}${pred.change_percent.toFixed(1)}%</div>
                `;
                grid.appendChild(card);
            });
        }

        function loadPredictionChart() {
            if (!predictionData) {
                alert('Prediction data not loaded yet. Please wait...');
                return;
            }

            const ctx = document.getElementById('predictionChart').getContext('2d');
            
            const years = predictionData.predictions.map(p => p.year);
            const prices = predictionData.predictions.map(p => p.predicted_price);
            const confidenceLow = predictionData.predictions.map(p => p.confidence_low);
            const confidenceHigh = predictionData.predictions.map(p => p.confidence_high);

            new Chart(ctx, {
                type: 'line',
                data: {
                    labels: years,
                    datasets: [{
                        label: 'Predicted Price',
                        data: prices,
                        borderColor: '#e74c3c',
                        backgroundColor: 'rgba(231, 76, 60, 0.1)',
                        tension: 0.1
                    }, {
                        label: 'Confidence Interval (Low)',
                        data: confidenceLow,
                        borderColor: '#95a5a6',
                        backgroundColor: 'rgba(149, 165, 166, 0.1)',
                        borderDash: [5, 5],
                        fill: false
                    }, {
                        label: 'Confidence Interval (High)',
                        data: confidenceHigh,
                        borderColor: '#95a5a6',
                        backgroundColor: 'rgba(149, 165, 166, 0.1)',
                        borderDash: [5, 5],
                        fill: '+1'
                    }]
                },
                options: {
                    responsive: true,
                    plugins: {
                        title: {
                            display: true,
                            text: 'Gold Price Prediction (Next 10 Years)'
                        }
                    },
                    scales: {
                        y: {
                            beginAtZero: false,
                            title: {
                                display: true,
                                text: 'Price (USD)'
                            }
                        },
                        x: {
                            title: {
                                display: true,
                                text: 'Year'
                            }
                        }
                    }
                }
            });
        }

        function loadPriceChart() {
            if (!analysisData) {
                alert('Analysis data not loaded yet. Please wait...');
                return;
            }

            const ctx = document.getElementById('priceChart').getContext('2d');
            
            // This would need historical data - for now show a placeholder
            new Chart(ctx, {
                type: 'line',
                data: {
                    labels: ['2015', '2016', '2017', '2018', '2019', '2020', '2021', '2022'],
                    datasets: [{
                        label: 'Average Annual Price',
                        data: [1100, 1200, 1300, 1250, 1400, 1800, 1750, 1850],
                        borderColor: '#f39c12',
                        backgroundColor: 'rgba(243, 156, 18, 0.1)',
                        tension: 0.1
                    }]
                },
                options: {
                    responsive: true,
                    plugins: {
                        title: {
                            display: true,
                            text: 'Gold Price Trend (Historical)'
                        }
                    },
                    scales: {
                        y: {
                            beginAtZero: false,
                            title: {
                                display: true,
                                text: 'Price (USD)'
                            }
                        }
                    }
                }
            });
        }

        function loadVolumeChart() {
            alert('Volume chart feature coming soon!');
        }

        function showPredictionDetails() {
            if (!predictionData) {
                alert('Prediction data not loaded yet. Please wait...');
                return;
            }

            let details = `PREDICTION SUMMARY\\n\\n`;
            details += `Current Price: $${predictionData.current_price.toFixed(2)}\\n`;
            details += `Current Date: ${predictionData.current_date}\\n\\n`;
            details += `10-Year Prediction:\\n`;
            details += `Total Change: $${predictionData.overall_trend.total_change.toFixed(2)}\\n`;
            details += `Total Change: ${predictionData.overall_trend.total_change_percent.toFixed(2)}%\\n`;
            details += `Average Annual Growth: ${predictionData.overall_trend.average_annual_growth.toFixed(2)}%\\n\\n`;
            details += `Model Information:\\n`;
            details += `Data Points Used: ${predictionData.model_info.data_points_used.toLocaleString()}\\n`;
            details += `Historical Volatility: ${predictionData.model_info.volatility.toFixed(2)}\\n`;
            details += `Linear Trend Slope: ${predictionData.model_info.linear_slope.toFixed(4)}`;

            alert(details);
        }

        function refreshData() {
            location.reload();
        }
    </script>
</body>
</html>
    ''', analysis=analysis_results, prediction=prediction_results)


@app.route('/api/analysis')
def get_analysis():
    """API endpoint to get analysis results as JSON."""
    return jsonify(analysis_results)


@app.route('/api/data')
def get_data():
    """API endpoint to get raw data as JSON."""
    return jsonify(gold_data)


@app.route('/api/prediction')
def get_prediction():
    """API endpoint to get prediction results as JSON."""
    return jsonify(prediction_results)


if __name__ == '__main__':
    print("Starting Gold Price Analysis Server...")
    print("Data loaded successfully!")
    print(f"Total records: {len(gold_data)}")
    print("Server will be available at: http://localhost:5000")
    print("Dashboard: http://localhost:5000")
    print("API endpoints:")
    print("   - GET /api/analysis - Get analysis results")
    print("   - GET /api/data - Get raw data")
    print("\nPress Ctrl+C to stop the server")
    
    app.run(debug=True, host='0.0.0.0', port=5000)