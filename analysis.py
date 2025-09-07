#!/usr/bin/env python3
"""
Gold Price Analysis - Simple and Clean
A streamlined gold price analysis tool using only built-in Python libraries.
"""

import csv
import statistics
from datetime import datetime, timedelta
from typing import List, Dict, Any
import math


def load_data() -> List[Dict[str, Any]]:
    """Load and preprocess gold price data from CSV file."""
    data = []
    try:
        with open('data/gold_data.csv', 'r') as file:
            reader = csv.DictReader(file)
            for row in reader:
                date_obj = datetime.strptime(row['Date'], '%d-%m-%Y')
                data.append({
                    'date': date_obj,
                    'price': float(row['Price']),
                    'volume': float(row['Volume']),
                    'year': date_obj.year,
                    'month': date_obj.month,
                    'month_name': date_obj.strftime('%B'),
                    'week_of_month': ((date_obj.day - 1) // 7) + 1
                })
        print(f"Loaded {len(data)} records successfully")
        return data
    except FileNotFoundError:
        print("Error: data/gold_data.csv not found")
        return []
    except Exception as e:
        print(f"Error loading data: {e}")
        return []


def analyze_data(data: List[Dict[str, Any]]) -> Dict[str, Any]:
    """Perform comprehensive analysis on gold price data."""
    if not data:
        return {}
    
    prices = [item['price'] for item in data]
    volumes = [item['volume'] for item in data]
    
    # Basic statistics
    analysis = {
        'total_records': len(data),
        'date_range': {
            'start': min(item['date'] for item in data).strftime('%Y-%m-%d'),
            'end': max(item['date'] for item in data).strftime('%Y-%m-%d')
        },
        'price_stats': {
            'min': min(prices),
            'max': max(prices),
            'mean': statistics.mean(prices),
            'median': statistics.median(prices)
        },
        'volume_stats': {
            'min': min(volumes),
            'max': max(volumes),
            'mean': statistics.mean(volumes)
        }
    }
    
    # Monthly analysis
    monthly_data = {}
    for item in data:
        month = item['month_name']
        if month not in monthly_data:
            monthly_data[month] = []
        monthly_data[month].append(item['price'])
    
    monthly_avg = {month: statistics.mean(prices) for month, prices in monthly_data.items()}
    analysis['monthly'] = {
        'highest': {
            'month': max(monthly_avg, key=monthly_avg.get),
            'price': monthly_avg[max(monthly_avg, key=monthly_avg.get)]
        },
        'lowest': {
            'month': min(monthly_avg, key=monthly_avg.get),
            'price': monthly_avg[min(monthly_avg, key=monthly_avg.get)]
        },
        'averages': monthly_avg
    }
    
    # Yearly analysis
    yearly_data = {}
    for item in data:
        year = item['year']
        if year not in yearly_data:
            yearly_data[year] = []
        yearly_data[year].append(item['price'])
    
    yearly_avg = {year: statistics.mean(prices) for year, prices in yearly_data.items()}
    analysis['yearly'] = {
        'highest': {
            'year': max(yearly_avg, key=yearly_avg.get),
            'price': yearly_avg[max(yearly_avg, key=yearly_avg.get)]
        },
        'lowest': {
            'year': min(yearly_avg, key=yearly_avg.get),
            'price': yearly_avg[min(yearly_avg, key=yearly_avg.get)]
        },
        'averages': yearly_avg
    }
    
    # Weekly analysis
    weekly_data = {}
    for item in data:
        week = item['week_of_month']
        if week not in weekly_data:
            weekly_data[week] = []
        weekly_data[week].append(item['price'])
    
    weekly_avg = {week: statistics.mean(prices) for week, prices in weekly_data.items()}
    analysis['weekly'] = {
        'highest': {
            'week': max(weekly_avg, key=weekly_avg.get),
            'price': weekly_avg[max(weekly_avg, key=weekly_avg.get)]
        },
        'averages': weekly_avg
    }
    
    # Top prices
    sorted_by_price = sorted(data, key=lambda x: x['price'], reverse=True)
    analysis['top_prices'] = {
        'highest': sorted_by_price[:5],
        'lowest': sorted(data, key=lambda x: x['price'])[:5]
    }
    
    # Price trend
    sorted_by_date = sorted(data, key=lambda x: x['date'])
    first_price = sorted_by_date[0]['price']
    last_price = sorted_by_date[-1]['price']
    price_change = last_price - first_price
    price_change_pct = (price_change / first_price) * 100
    
    analysis['trend'] = {
        'first_price': first_price,
        'last_price': last_price,
        'change': price_change,
        'change_percent': price_change_pct
    }
    
    return analysis


def predict_gold_prices(data: List[Dict[str, Any]], years: int = 10) -> Dict[str, Any]:
    """Predict gold prices for the next N years using multiple methods."""
    if not data:
        return {}
    
    # Sort data by date
    sorted_data = sorted(data, key=lambda x: x['date'])
    prices = [item['price'] for item in sorted_data]
    dates = [item['date'] for item in sorted_data]
    
    # Convert dates to numeric values for regression
    start_date = dates[0]
    numeric_dates = [(date - start_date).days for date in dates]
    
    # Method 1: Linear Trend Analysis
    n = len(prices)
    sum_x = sum(numeric_dates)
    sum_y = sum(prices)
    sum_xy = sum(x * y for x, y in zip(numeric_dates, prices))
    sum_x2 = sum(x * x for x in numeric_dates)
    
    # Calculate linear regression coefficients
    slope = (n * sum_xy - sum_x * sum_y) / (n * sum_x2 - sum_x * sum_x)
    intercept = (sum_y - slope * sum_x) / n
    
    # Method 2: Moving Average Trend
    # Calculate 30-day moving average
    window = min(30, len(prices))
    moving_avg = []
    for i in range(window - 1, len(prices)):
        avg = sum(prices[i - window + 1:i + 1]) / window
        moving_avg.append(avg)
    
    # Calculate trend from moving average
    if len(moving_avg) > 1:
        ma_slope = (moving_avg[-1] - moving_avg[0]) / len(moving_avg)
    else:
        ma_slope = 0
    
    # Method 3: Volatility Analysis
    price_changes = [prices[i] - prices[i-1] for i in range(1, len(prices))]
    volatility = statistics.stdev(price_changes) if len(price_changes) > 1 else 0
    avg_change = statistics.mean(price_changes) if price_changes else 0
    
    # Generate predictions
    predictions = []
    last_date = dates[-1]
    last_price = prices[-1]
    
    for year in range(1, years + 1):
        # Calculate days from last date
        future_date = last_date + timedelta(days=365 * year)
        days_ahead = (future_date - start_date).days
        
        # Linear regression prediction
        linear_pred = intercept + slope * days_ahead
        
        # Moving average trend prediction
        ma_pred = last_price + (ma_slope * 365 * year)
        
        # Volatility-adjusted prediction
        vol_pred = last_price + (avg_change * 365 * year)
        
        # Weighted average of all methods
        final_pred = (linear_pred * 0.4 + ma_pred * 0.3 + vol_pred * 0.3)
        
        # Add some randomness based on historical volatility
        confidence_interval = volatility * math.sqrt(year)
        
        predictions.append({
            'year': future_date.year,
            'date': future_date.strftime('%Y-%m-%d'),
            'predicted_price': round(final_pred, 2),
            'confidence_low': round(final_pred - confidence_interval, 2),
            'confidence_high': round(final_pred + confidence_interval, 2),
            'change_from_current': round(final_pred - last_price, 2),
            'change_percent': round(((final_pred - last_price) / last_price) * 100, 2)
        })
    
    # Calculate overall trend
    first_pred = predictions[0]['predicted_price']
    last_pred = predictions[-1]['predicted_price']
    total_change = last_pred - last_price
    total_change_percent = (total_change / last_price) * 100
    
    return {
        'current_price': last_price,
        'current_date': last_date.strftime('%Y-%m-%d'),
        'predictions': predictions,
        'overall_trend': {
            'total_change': round(total_change, 2),
            'total_change_percent': round(total_change_percent, 2),
            'average_annual_growth': round(total_change_percent / years, 2)
        },
        'model_info': {
            'linear_slope': round(slope, 4),
            'volatility': round(volatility, 2),
            'avg_daily_change': round(avg_change, 4),
            'data_points_used': len(prices)
        }
    }


def print_prediction_analysis(prediction: Dict[str, Any]) -> None:
    """Print formatted prediction results."""
    if not prediction:
        print("No prediction data to display")
        return
    
    print("\n" + "="*70)
    print("GOLD PRICE PREDICTION - NEXT 10 YEARS")
    print("="*70)
    
    print(f"\nCURRENT STATUS:")
    print(f"   Current Price: ${prediction['current_price']:.2f}")
    print(f"   Current Date: {prediction['current_date']}")
    
    print(f"\nOVERALL PREDICTION TREND:")
    print(f"   Total Change (10 years): ${prediction['overall_trend']['total_change']:.2f}")
    print(f"   Total Change Percentage: {prediction['overall_trend']['total_change_percent']:+.2f}%")
    print(f"   Average Annual Growth: {prediction['overall_trend']['average_annual_growth']:+.2f}%")
    
    print(f"\nYEARLY PREDICTIONS:")
    for pred in prediction['predictions']:
        print(f"   {pred['year']}: ${pred['predicted_price']:.2f} "
              f"({pred['change_percent']:+.1f}%) "
              f"[${pred['confidence_low']:.2f} - ${pred['confidence_high']:.2f}]")
    
    print(f"\nMODEL INFORMATION:")
    print(f"   Linear Trend Slope: {prediction['model_info']['linear_slope']:.4f}")
    print(f"   Historical Volatility: {prediction['model_info']['volatility']:.2f}")
    print(f"   Average Daily Change: {prediction['model_info']['avg_daily_change']:.4f}")
    print(f"   Data Points Used: {prediction['model_info']['data_points_used']:,}")
    
    print("\n" + "="*70)
    print("PREDICTION COMPLETE!")
    print("="*70)


def print_analysis(analysis: Dict[str, Any]) -> None:
    """Print formatted analysis results."""
    if not analysis:
        print("No analysis data to display")
        return
    
    print("\n" + "="*60)
    print("GOLD PRICE ANALYSIS RESULTS")
    print("="*60)
    
    # Basic statistics
    print(f"\nBASIC STATISTICS:")
    print(f"   Total records: {analysis['total_records']:,}")
    print(f"   Date range: {analysis['date_range']['start']} to {analysis['date_range']['end']}")
    print(f"   Price range: ${analysis['price_stats']['min']:.2f} to ${analysis['price_stats']['max']:.2f}")
    print(f"   Average price: ${analysis['price_stats']['mean']:.2f}")
    print(f"   Median price: ${analysis['price_stats']['median']:.2f}")
    print(f"   Average volume: {analysis['volume_stats']['mean']:.2f}")
    
    # Monthly analysis
    print(f"\nMONTHLY ANALYSIS:")
    print(f"   Highest average: {analysis['monthly']['highest']['month']} (${analysis['monthly']['highest']['price']:.2f})")
    print(f"   Lowest average: {analysis['monthly']['lowest']['month']} (${analysis['monthly']['lowest']['price']:.2f})")
    
    # Yearly analysis
    print(f"\nYEARLY ANALYSIS:")
    print(f"   Best year: {analysis['yearly']['highest']['year']} (${analysis['yearly']['highest']['price']:.2f})")
    print(f"   Lowest year: {analysis['yearly']['lowest']['year']} (${analysis['yearly']['lowest']['price']:.2f})")
    
    # Weekly analysis
    week_labels = {1: 'Week 1 (1-7)', 2: 'Week 2 (8-14)', 3: 'Week 3 (15-21)', 
                   4: 'Week 4 (22-28)', 5: 'Week 5 (29-31)'}
    print(f"\nWEEKLY ANALYSIS:")
    print(f"   Highest average: {week_labels[analysis['weekly']['highest']['week']]} (${analysis['weekly']['highest']['price']:.2f})")
    
    # Price trend
    print(f"\nPRICE TREND:")
    print(f"   First price: ${analysis['trend']['first_price']:.2f}")
    print(f"   Last price: ${analysis['trend']['last_price']:.2f}")
    print(f"   Total change: ${analysis['trend']['change']:.2f} ({analysis['trend']['change_percent']:+.2f}%)")
    
    # Top prices
    print(f"\nTOP 5 HIGHEST PRICES:")
    for i, item in enumerate(analysis['top_prices']['highest'], 1):
        print(f"   {i}. ${item['price']:.2f} on {item['date'].strftime('%Y-%m-%d')}")
    
    print(f"\nTOP 5 LOWEST PRICES:")
    for i, item in enumerate(analysis['top_prices']['lowest'], 1):
        print(f"   {i}. ${item['price']:.2f} on {item['date'].strftime('%Y-%m-%d')}")
    
    print("\n" + "="*60)
    print("ANALYSIS COMPLETE!")
    print("="*60)


def main():
    """Main function to run the analysis."""
    print("Gold Price Analysis - Starting...")
    
    # Load data
    data = load_data()
    if not data:
        return
    
    # Analyze data
    analysis = analyze_data(data)
    
    # Print results
    print_analysis(analysis)
    
    # Generate predictions
    print("\nGenerating price predictions...")
    prediction = predict_gold_prices(data, years=10)
    
    # Print prediction results
    print_prediction_analysis(prediction)


if __name__ == "__main__":
    main()
