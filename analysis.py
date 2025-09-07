#!/usr/bin/env python3
"""
Gold Price Analysis - Simple and Clean
A streamlined gold price analysis tool using only built-in Python libraries.
"""

import csv
import statistics
from datetime import datetime
from typing import List, Dict, Any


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
        print(f"✅ Loaded {len(data)} records successfully")
        return data
    except FileNotFoundError:
        print("❌ Error: data/gold_data.csv not found")
        return []
    except Exception as e:
        print(f"❌ Error loading data: {e}")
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


def print_analysis(analysis: Dict[str, Any]) -> None:
    """Print formatted analysis results."""
    if not analysis:
        print("❌ No analysis data to display")
        return
    
    print("\n" + "="*60)
    print("🏆 GOLD PRICE ANALYSIS RESULTS")
    print("="*60)
    
    # Basic statistics
    print(f"\n📊 BASIC STATISTICS:")
    print(f"   Total records: {analysis['total_records']:,}")
    print(f"   Date range: {analysis['date_range']['start']} to {analysis['date_range']['end']}")
    print(f"   Price range: ${analysis['price_stats']['min']:.2f} to ${analysis['price_stats']['max']:.2f}")
    print(f"   Average price: ${analysis['price_stats']['mean']:.2f}")
    print(f"   Median price: ${analysis['price_stats']['median']:.2f}")
    print(f"   Average volume: {analysis['volume_stats']['mean']:.2f}")
    
    # Monthly analysis
    print(f"\n📅 MONTHLY ANALYSIS:")
    print(f"   Highest average: {analysis['monthly']['highest']['month']} (${analysis['monthly']['highest']['price']:.2f})")
    print(f"   Lowest average: {analysis['monthly']['lowest']['month']} (${analysis['monthly']['lowest']['price']:.2f})")
    
    # Yearly analysis
    print(f"\n📈 YEARLY ANALYSIS:")
    print(f"   Best year: {analysis['yearly']['highest']['year']} (${analysis['yearly']['highest']['price']:.2f})")
    print(f"   Lowest year: {analysis['yearly']['lowest']['year']} (${analysis['yearly']['lowest']['price']:.2f})")
    
    # Weekly analysis
    week_labels = {1: 'Week 1 (1-7)', 2: 'Week 2 (8-14)', 3: 'Week 3 (15-21)', 
                   4: 'Week 4 (22-28)', 5: 'Week 5 (29-31)'}
    print(f"\n📅 WEEKLY ANALYSIS:")
    print(f"   Highest average: {week_labels[analysis['weekly']['highest']['week']]} (${analysis['weekly']['highest']['price']:.2f})")
    
    # Price trend
    print(f"\n📈 PRICE TREND:")
    print(f"   First price: ${analysis['trend']['first_price']:.2f}")
    print(f"   Last price: ${analysis['trend']['last_price']:.2f}")
    print(f"   Total change: ${analysis['trend']['change']:.2f} ({analysis['trend']['change_percent']:+.2f}%)")
    
    # Top prices
    print(f"\n🏆 TOP 5 HIGHEST PRICES:")
    for i, item in enumerate(analysis['top_prices']['highest'], 1):
        print(f"   {i}. ${item['price']:.2f} on {item['date'].strftime('%Y-%m-%d')}")
    
    print(f"\n📉 TOP 5 LOWEST PRICES:")
    for i, item in enumerate(analysis['top_prices']['lowest'], 1):
        print(f"   {i}. ${item['price']:.2f} on {item['date'].strftime('%Y-%m-%d')}")
    
    print("\n" + "="*60)
    print("✅ ANALYSIS COMPLETE!")
    print("="*60)


def main():
    """Main function to run the analysis."""
    print("🔍 Gold Price Analysis - Starting...")
    
    # Load data
    data = load_data()
    if not data:
        return
    
    # Analyze data
    analysis = analyze_data(data)
    
    # Print results
    print_analysis(analysis)


if __name__ == "__main__":
    main()
