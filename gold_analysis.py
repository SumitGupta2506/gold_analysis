# Gold Price Analysis - Comprehensive Visualization
# This script contains all the analysis code that can be run in Jupyter notebook cells

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

# Set style for better looking plots
plt.style.use('seaborn-v0_8')
sns.set_palette("husl")

# Set figure size for all plots
plt.rcParams['figure.figsize'] = (12, 8)
plt.rcParams['font.size'] = 10

def load_and_preprocess_data():
    """Load and preprocess the gold data"""
    # Load the data
    df = pd.read_csv('data/gold_data.csv')
    
    # Convert Date column to datetime
    df['Date'] = pd.to_datetime(df['Date'], format='%d-%m-%Y')
    
    # Extract year, month, and week information
    df['Year'] = df['Date'].dt.year
    df['Month'] = df['Date'].dt.month
    df['Month_Name'] = df['Date'].dt.strftime('%B')
    df['Week'] = df['Date'].dt.isocalendar().week
    df['Week_of_Month'] = ((df['Date'].dt.day - 1) // 7) + 1
    
    return df

def plot_monthly_highest_price(df):
    """Plot 1: Graph showing which month has the highest gold price"""
    # Calculate average price by month
    monthly_avg = df.groupby('Month_Name')['Price'].mean().reindex([
        'January', 'February', 'March', 'April', 'May', 'June',
        'July', 'August', 'September', 'October', 'November', 'December'
    ])
    
    # Create the plot
    plt.figure(figsize=(14, 8))
    bars = plt.bar(monthly_avg.index, monthly_avg.values, color='gold', edgecolor='darkgoldenrod', linewidth=1)
    
    # Highlight the highest month
    max_month = monthly_avg.idxmax()
    max_value = monthly_avg.max()
    for i, (month, value) in enumerate(zip(monthly_avg.index, monthly_avg.values)):
        if month == max_month:
            bars[i].set_color('red')
            bars[i].set_edgecolor('darkred')
            plt.text(i, value + 5, f'${value:.2f}', ha='center', va='bottom', 
                    fontweight='bold', fontsize=12, color='darkred')
        else:
            plt.text(i, value + 2, f'${value:.2f}', ha='center', va='bottom', fontsize=10)
    
    plt.title('Average Gold Price by Month', fontsize=16, fontweight='bold', pad=20)
    plt.xlabel('Month', fontsize=12)
    plt.ylabel('Average Price (USD)', fontsize=12)
    plt.xticks(rotation=45)
    plt.grid(axis='y', alpha=0.3)
    plt.tight_layout()
    
    # Add annotation
    plt.figtext(0.5, 0.02, f'Highest average price: {max_month} (${max_value:.2f})', 
               ha='center', fontsize=12, fontweight='bold', color='darkred')
    
    plt.show()
    print(f"\nHighest average gold price is in {max_month}: ${max_value:.2f}")

def plot_weekly_highest_price(df):
    """Plot 2: Graph showing which week of a month has the highest price"""
    # Calculate average price by week of month
    weekly_avg = df.groupby('Week_of_Month')['Price'].mean()
    
    # Create the plot
    plt.figure(figsize=(12, 8))
    bars = plt.bar(weekly_avg.index, weekly_avg.values, color='lightblue', edgecolor='navy', linewidth=1)
    
    # Highlight the highest week
    max_week = weekly_avg.idxmax()
    max_value = weekly_avg.max()
    for i, (week, value) in enumerate(zip(weekly_avg.index, weekly_avg.values)):
        if week == max_week:
            bars[i].set_color('red')
            bars[i].set_edgecolor('darkred')
            plt.text(week, value + 3, f'${value:.2f}', ha='center', va='bottom', 
                    fontweight='bold', fontsize=12, color='darkred')
        else:
            plt.text(week, value + 1, f'${value:.2f}', ha='center', va='bottom', fontsize=10)
    
    plt.title('Average Gold Price by Week of Month', fontsize=16, fontweight='bold', pad=20)
    plt.xlabel('Week of Month', fontsize=12)
    plt.ylabel('Average Price (USD)', fontsize=12)
    plt.xticks(range(1, 6))
    plt.grid(axis='y', alpha=0.3)
    plt.tight_layout()
    
    # Add annotation
    week_labels = {1: 'Week 1 (1-7)', 2: 'Week 2 (8-14)', 3: 'Week 3 (15-21)', 4: 'Week 4 (22-28)', 5: 'Week 5 (29-31)'}
    plt.figtext(0.5, 0.02, f'Highest average price: {week_labels[max_week]} (${max_value:.2f})', 
               ha='center', fontsize=12, fontweight='bold', color='darkred')
    
    plt.show()
    print(f"\nHighest average gold price is in {week_labels[max_week]}: ${max_value:.2f}")

def plot_yearly_highest_price(df):
    """Plot 3: Graph showing which year has the highest gold price"""
    # Calculate average price by year
    yearly_avg = df.groupby('Year')['Price'].mean().sort_index()
    
    # Create the plot
    plt.figure(figsize=(14, 8))
    bars = plt.bar(yearly_avg.index, yearly_avg.values, color='gold', edgecolor='darkgoldenrod', linewidth=1)
    
    # Highlight the highest year
    max_year = yearly_avg.idxmax()
    max_value = yearly_avg.max()
    for i, (year, value) in enumerate(zip(yearly_avg.index, yearly_avg.values)):
        if year == max_year:
            bars[i].set_color('red')
            bars[i].set_edgecolor('darkred')
            plt.text(year, value + 10, f'${value:.2f}', ha='center', va='bottom', 
                    fontweight='bold', fontsize=12, color='darkred')
        else:
            plt.text(year, value + 5, f'${value:.2f}', ha='center', va='bottom', fontsize=10)
    
    plt.title('Average Gold Price by Year', fontsize=16, fontweight='bold', pad=20)
    plt.xlabel('Year', fontsize=12)
    plt.ylabel('Average Price (USD)', fontsize=12)
    plt.grid(axis='y', alpha=0.3)
    plt.tight_layout()
    
    # Add annotation
    plt.figtext(0.5, 0.02, f'Highest average price: {max_year} (${max_value:.2f})', 
               ha='center', fontsize=12, fontweight='bold', color='darkred')
    
    plt.show()
    print(f"\nHighest average gold price is in {max_year}: ${max_value:.2f}")

def plot_yearly_lowest_price(df):
    """Plot 4: Graph showing which year has the lowest gold price"""
    # Calculate average price by year
    yearly_avg = df.groupby('Year')['Price'].mean().sort_index()
    
    # Create the plot
    plt.figure(figsize=(14, 8))
    bars = plt.bar(yearly_avg.index, yearly_avg.values, color='lightblue', edgecolor='navy', linewidth=1)
    
    # Highlight the lowest year
    min_year = yearly_avg.idxmin()
    min_value = yearly_avg.min()
    for i, (year, value) in enumerate(zip(yearly_avg.index, yearly_avg.values)):
        if year == min_year:
            bars[i].set_color('green')
            bars[i].set_edgecolor('darkgreen')
            plt.text(year, value + 10, f'${value:.2f}', ha='center', va='bottom', 
                    fontweight='bold', fontsize=12, color='darkgreen')
        else:
            plt.text(year, value + 5, f'${value:.2f}', ha='center', va='bottom', fontsize=10)
    
    plt.title('Average Gold Price by Year (Highlighting Lowest)', fontsize=16, fontweight='bold', pad=20)
    plt.xlabel('Year', fontsize=12)
    plt.ylabel('Average Price (USD)', fontsize=12)
    plt.grid(axis='y', alpha=0.3)
    plt.tight_layout()
    
    # Add annotation
    plt.figtext(0.5, 0.02, f'Lowest average price: {min_year} (${min_value:.2f})', 
               ha='center', fontsize=12, fontweight='bold', color='darkgreen')
    
    plt.show()
    print(f"\nLowest average gold price is in {min_year}: ${min_value:.2f}")

def plot_highest_volume(df):
    """Plot 5: Graph showing which year and month has the highest volume"""
    # Calculate average volume by year and month
    volume_by_year_month = df.groupby(['Year', 'Month_Name'])['Volume'].mean().reset_index()
    volume_by_year_month['Year_Month'] = volume_by_year_month['Year'].astype(str) + ' - ' + volume_by_year_month['Month_Name']
    
    # Sort by volume to get top 15
    top_volume = volume_by_year_month.nlargest(15, 'Volume')
    
    # Create the plot
    plt.figure(figsize=(16, 10))
    bars = plt.barh(top_volume['Year_Month'], top_volume['Volume'], color='orange', edgecolor='darkorange', linewidth=1)
    
    # Highlight the highest volume
    max_volume_idx = top_volume['Volume'].idxmax()
    max_volume = top_volume.loc[max_volume_idx, 'Volume']
    max_year_month = top_volume.loc[max_volume_idx, 'Year_Month']
    
    for i, (year_month, volume) in enumerate(zip(top_volume['Year_Month'], top_volume['Volume'])):
        if volume == max_volume:
            bars[i].set_color('red')
            bars[i].set_edgecolor('darkred')
            plt.text(volume + 5, i, f'{volume:.2f}', ha='left', va='center', 
                    fontweight='bold', fontsize=11, color='darkred')
        else:
            plt.text(volume + 2, i, f'{volume:.2f}', ha='left', va='center', fontsize=10)
    
    plt.title('Top 15 Highest Average Volume by Year and Month', fontsize=16, fontweight='bold', pad=20)
    plt.xlabel('Average Volume', fontsize=12)
    plt.ylabel('Year - Month', fontsize=12)
    plt.grid(axis='x', alpha=0.3)
    plt.tight_layout()
    
    # Add annotation
    plt.figtext(0.5, 0.02, f'Highest average volume: {max_year_month} ({max_volume:.2f})', 
               ha='center', fontsize=12, fontweight='bold', color='darkred')
    
    plt.show()
    print(f"\nHighest average volume is in {max_year_month}: {max_volume:.2f}")

def plot_lowest_volume(df):
    """Plot 6: Graph showing which year and month has the lowest volume"""
    # Calculate average volume by year and month
    volume_by_year_month = df.groupby(['Year', 'Month_Name'])['Volume'].mean().reset_index()
    volume_by_year_month['Year_Month'] = volume_by_year_month['Year'].astype(str) + ' - ' + volume_by_year_month['Month_Name']
    
    # Sort by volume to get bottom 15 (excluding zero volumes)
    non_zero_volume = volume_by_year_month[volume_by_year_month['Volume'] > 0]
    lowest_volume = non_zero_volume.nsmallest(15, 'Volume')
    
    # Create the plot
    plt.figure(figsize=(16, 10))
    bars = plt.barh(lowest_volume['Year_Month'], lowest_volume['Volume'], color='lightgreen', edgecolor='darkgreen', linewidth=1)
    
    # Highlight the lowest volume
    min_volume_idx = lowest_volume['Volume'].idxmin()
    min_volume = lowest_volume.loc[min_volume_idx, 'Volume']
    min_year_month = lowest_volume.loc[min_volume_idx, 'Year_Month']
    
    for i, (year_month, volume) in enumerate(zip(lowest_volume['Year_Month'], lowest_volume['Volume'])):
        if volume == min_volume:
            bars[i].set_color('red')
            bars[i].set_edgecolor('darkred')
            plt.text(volume + 0.1, i, f'{volume:.2f}', ha='left', va='center', 
                    fontweight='bold', fontsize=11, color='darkred')
        else:
            plt.text(volume + 0.05, i, f'{volume:.2f}', ha='left', va='center', fontsize=10)
    
    plt.title('Top 15 Lowest Average Volume by Year and Month', fontsize=16, fontweight='bold', pad=20)
    plt.xlabel('Average Volume', fontsize=12)
    plt.ylabel('Year - Month', fontsize=12)
    plt.grid(axis='x', alpha=0.3)
    plt.tight_layout()
    
    # Add annotation
    plt.figtext(0.5, 0.02, f'Lowest average volume: {min_year_month} ({min_volume:.2f})', 
               ha='center', fontsize=12, fontweight='bold', color='darkred')
    
    plt.show()
    print(f"\nLowest average volume is in {min_year_month}: {min_volume:.2f}")

def plot_additional_analysis(df):
    """Plot 7: Additional Analysis - Price Trends Over Time"""
    # Create a comprehensive overview plot
    fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(20, 16))
    
    # 1. Price trend over time
    df_sorted = df.sort_values('Date')
    ax1.plot(df_sorted['Date'], df_sorted['Price'], color='gold', linewidth=1)
    ax1.set_title('Gold Price Trend Over Time', fontsize=14, fontweight='bold')
    ax1.set_xlabel('Date')
    ax1.set_ylabel('Price (USD)')
    ax1.grid(True, alpha=0.3)
    
    # 2. Volume trend over time
    ax2.plot(df_sorted['Date'], df_sorted['Volume'], color='blue', linewidth=1)
    ax2.set_title('Gold Volume Trend Over Time', fontsize=14, fontweight='bold')
    ax2.set_xlabel('Date')
    ax2.set_ylabel('Volume')
    ax2.grid(True, alpha=0.3)
    
    # 3. Price distribution
    ax3.hist(df['Price'], bins=50, color='gold', edgecolor='darkgoldenrod', alpha=0.7)
    ax3.set_title('Gold Price Distribution', fontsize=14, fontweight='bold')
    ax3.set_xlabel('Price (USD)')
    ax3.set_ylabel('Frequency')
    ax3.grid(True, alpha=0.3)
    
    # 4. Monthly price box plot
    monthly_data = [df[df['Month'] == month]['Price'].values for month in range(1, 13)]
    month_labels = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 
                    'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
    bp = ax4.boxplot(monthly_data, labels=month_labels, patch_artist=True)
    for patch in bp['boxes']:
        patch.set_facecolor('lightblue')
        patch.set_alpha(0.7)
    ax4.set_title('Gold Price Distribution by Month', fontsize=14, fontweight='bold')
    ax4.set_xlabel('Month')
    ax4.set_ylabel('Price (USD)')
    ax4.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.show()
    
    # Summary statistics
    print("\n=== SUMMARY STATISTICS ===")
    print(f"Total data points: {len(df)}")
    print(f"Date range: {df['Date'].min()} to {df['Date'].max()}")
    print(f"Price range: ${df['Price'].min():.2f} to ${df['Price'].max():.2f}")
    print(f"Average price: ${df['Price'].mean():.2f}")
    print(f"Average volume: {df['Volume'].mean():.2f}")

def run_all_analysis():
    """Run all the analysis and create all plots"""
    print("Loading and preprocessing data...")
    df = load_and_preprocess_data()
    
    print("\nDataset Shape:", df.shape)
    print("Columns:", df.columns.tolist())
    print(f"Date Range: {df['Date'].min()} to {df['Date'].max()}")
    
    print("\n" + "="*50)
    print("1. MONTHLY HIGHEST PRICE ANALYSIS")
    print("="*50)
    plot_monthly_highest_price(df)
    
    print("\n" + "="*50)
    print("2. WEEKLY HIGHEST PRICE ANALYSIS")
    print("="*50)
    plot_weekly_highest_price(df)
    
    print("\n" + "="*50)
    print("3. YEARLY HIGHEST PRICE ANALYSIS")
    print("="*50)
    plot_yearly_highest_price(df)
    
    print("\n" + "="*50)
    print("4. YEARLY LOWEST PRICE ANALYSIS")
    print("="*50)
    plot_yearly_lowest_price(df)
    
    print("\n" + "="*50)
    print("5. HIGHEST VOLUME ANALYSIS")
    print("="*50)
    plot_highest_volume(df)
    
    print("\n" + "="*50)
    print("6. LOWEST VOLUME ANALYSIS")
    print("="*50)
    plot_lowest_volume(df)
    
    print("\n" + "="*50)
    print("7. ADDITIONAL ANALYSIS")
    print("="*50)
    plot_additional_analysis(df)

if __name__ == "__main__":
    run_all_analysis()
