import tkinter as tk
from tkinter import ttk, messagebox
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime, timedelta
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import warnings
warnings.filterwarnings('ignore')

# Set style for better looking plots
plt.style.use('seaborn-v0_8')
sns.set_palette("husl")

class GoldAnalysisUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Gold Price Analysis - Interactive Dashboard")
        self.root.geometry("1200x800")
        self.root.configure(bg='#f0f0f0')
        
        # Load data once
        self.load_data()
        
        # Create main menu
        self.create_main_menu()
        
    def load_data(self):
        """Load and preprocess the gold data"""
        try:
            # Load the data
            self.df = pd.read_csv('data/gold_data.csv')
            
            # Convert Date column to datetime
            self.df['Date'] = pd.to_datetime(self.df['Date'], format='%d-%m-%Y')
            
            # Extract year, month, and week information
            self.df['Year'] = self.df['Date'].dt.year
            self.df['Month'] = self.df['Date'].dt.month
            self.df['Month_Name'] = self.df['Date'].dt.strftime('%B')
            self.df['Week'] = self.df['Date'].dt.isocalendar().week
            self.df['Week_of_Month'] = ((self.df['Date'].dt.day - 1) // 7) + 1
            
            print("Data loaded successfully!")
            print(f"Dataset Shape: {self.df.shape}")
            print(f"Date Range: {self.df['Date'].min()} to {self.df['Date'].max()}")
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load data: {str(e)}")
    
    def create_main_menu(self):
        """Create the main menu with all buttons"""
        # Clear existing widgets
        for widget in self.root.winfo_children():
            widget.destroy()
        
        # Main title
        title_label = tk.Label(
            self.root, 
            text="Gold Price Analysis Dashboard", 
            font=("Arial", 24, "bold"),
            bg='#f0f0f0',
            fg='#2c3e50'
        )
        title_label.pack(pady=20)
        
        # Subtitle
        subtitle_label = tk.Label(
            self.root,
            text="Select an analysis to view the visualization",
            font=("Arial", 12),
            bg='#f0f0f0',
            fg='#7f8c8d'
        )
        subtitle_label.pack(pady=10)
        
        # Create frame for buttons
        button_frame = tk.Frame(self.root, bg='#f0f0f0')
        button_frame.pack(pady=30)
        
        # Button configurations
        buttons = [
            ("1. Monthly Highest Price", self.show_monthly_highest_price, '#3498db'),
            ("2. Weekly Highest Price", self.show_weekly_highest_price, '#e74c3c'),
            ("3. Yearly Highest Price", self.show_yearly_highest_price, '#f39c12'),
            ("4. Yearly Lowest Price", self.show_yearly_lowest_price, '#27ae60'),
            ("5. Highest Volume", self.show_highest_volume, '#9b59b6'),
            ("6. Lowest Volume", self.show_lowest_volume, '#e67e22'),
            ("7. Additional Analysis", self.show_additional_analysis, '#34495e'),
            ("8. Gold Price Prediction", self.show_price_prediction, '#1abc9c')
        ]
        
        # Create buttons in a grid
        for i, (text, command, color) in enumerate(buttons):
            row = i // 2
            col = i % 2
            
            btn = tk.Button(
                button_frame,
                text=text,
                command=command,
                font=("Arial", 12, "bold"),
                bg=color,
                fg='white',
                width=25,
                height=2,
                relief='raised',
                cursor='hand2'
            )
            btn.grid(row=row, column=col, padx=20, pady=15)
        
        # Summary statistics
        self.create_summary_stats()
    
    def create_summary_stats(self):
        """Create summary statistics display"""
        stats_frame = tk.Frame(self.root, bg='#f0f0f0')
        stats_frame.pack(pady=20)
        
        stats_text = f"""
        Dataset Summary:
        • Total Data Points: {len(self.df):,}
        • Date Range: {self.df['Date'].min().strftime('%Y-%m-%d')} to {self.df['Date'].max().strftime('%Y-%m-%d')}
        • Price Range: ${self.df['Price'].min():.2f} to ${self.df['Price'].max():.2f}
        • Average Price: ${self.df['Price'].mean():.2f}
        • Average Volume: {self.df['Volume'].mean():.2f}
        """
        
        stats_label = tk.Label(
            stats_frame,
            text=stats_text,
            font=("Courier", 10),
            bg='#ecf0f1',
            fg='#2c3e50',
            justify='left',
            relief='sunken',
            padx=20,
            pady=10
        )
        stats_label.pack()
    
    def create_graph_window(self, title, plot_function):
        """Create a new window for displaying graphs"""
        # Create new window
        graph_window = tk.Toplevel(self.root)
        graph_window.title(title)
        graph_window.geometry("1000x700")
        graph_window.configure(bg='#f0f0f0')
        
        # Title
        title_label = tk.Label(
            graph_window,
            text=title,
            font=("Arial", 18, "bold"),
            bg='#f0f0f0',
            fg='#2c3e50'
        )
        title_label.pack(pady=10)
        
        # Create matplotlib figure
        fig = plt.figure(figsize=(12, 8))
        canvas = FigureCanvasTkAgg(fig, master=graph_window)
        canvas.draw()
        canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        # Call the plot function
        plot_function(fig)
        canvas.draw()
        
        # Back button
        back_btn = tk.Button(
            graph_window,
            text="← Back to Main Menu",
            command=graph_window.destroy,
            font=("Arial", 12, "bold"),
            bg='#e74c3c',
            fg='white',
            relief='raised',
            cursor='hand2'
        )
        back_btn.pack(pady=10)
    
    def show_monthly_highest_price(self):
        """Show monthly highest price analysis"""
        def plot_function(fig):
            # Calculate average price by month
            monthly_avg = self.df.groupby('Month_Name')['Price'].mean().reindex([
                'January', 'February', 'March', 'April', 'May', 'June',
                'July', 'August', 'September', 'October', 'November', 'December'
            ])
            
            plt.clf()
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
        
        self.create_graph_window("Monthly Highest Price Analysis", plot_function)
    
    def show_weekly_highest_price(self):
        """Show weekly highest price analysis"""
        def plot_function(fig):
            # Calculate average price by week of month
            weekly_avg = self.df.groupby('Week_of_Month')['Price'].mean()
            
            plt.clf()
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
        
        self.create_graph_window("Weekly Highest Price Analysis", plot_function)
    
    def show_yearly_highest_price(self):
        """Show yearly highest price analysis"""
        def plot_function(fig):
            # Calculate average price by year
            yearly_avg = self.df.groupby('Year')['Price'].mean().sort_index()
            
            plt.clf()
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
        
        self.create_graph_window("Yearly Highest Price Analysis", plot_function)
    
    def show_yearly_lowest_price(self):
        """Show yearly lowest price analysis"""
        def plot_function(fig):
            # Calculate average price by year
            yearly_avg = self.df.groupby('Year')['Price'].mean().sort_index()
            
            plt.clf()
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
        
        self.create_graph_window("Yearly Lowest Price Analysis", plot_function)
    
    def show_highest_volume(self):
        """Show highest volume analysis"""
        def plot_function(fig):
            # Calculate average volume by year and month
            volume_by_year_month = self.df.groupby(['Year', 'Month_Name'])['Volume'].mean().reset_index()
            volume_by_year_month['Year_Month'] = volume_by_year_month['Year'].astype(str) + ' - ' + volume_by_year_month['Month_Name']
            
            # Sort by volume to get top 15
            top_volume = volume_by_year_month.nlargest(15, 'Volume')
            
            plt.clf()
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
        
        self.create_graph_window("Highest Volume Analysis", plot_function)
    
    def show_lowest_volume(self):
        """Show lowest volume analysis"""
        def plot_function(fig):
            # Calculate average volume by year and month
            volume_by_year_month = self.df.groupby(['Year', 'Month_Name'])['Volume'].mean().reset_index()
            volume_by_year_month['Year_Month'] = volume_by_year_month['Year'].astype(str) + ' - ' + volume_by_year_month['Month_Name']
            
            # Sort by volume to get bottom 15 (excluding zero volumes)
            non_zero_volume = volume_by_year_month[volume_by_year_month['Volume'] > 0]
            lowest_volume = non_zero_volume.nsmallest(15, 'Volume')
            
            plt.clf()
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
        
        self.create_graph_window("Lowest Volume Analysis", plot_function)
    
    def show_additional_analysis(self):
        """Show additional analysis with multiple subplots"""
        def plot_function(fig):
            plt.clf()
            # Create a comprehensive overview plot
            fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(16, 12))
            
            # 1. Price trend over time
            df_sorted = self.df.sort_values('Date')
            ax1.plot(df_sorted['Date'], df_sorted['Price'], color='blue', linewidth=2, label='Historical Data')
            ax1.set_title('Gold Price Trend Over Time', fontsize=14, fontweight='bold')
            ax1.set_xlabel('Date')
            ax1.set_ylabel('Price (USD)')
            ax1.grid(True, alpha=0.3)
            
            # 2. Volume trend over time
            ax2.plot(df_sorted['Date'], df_sorted['Volume'], color='orange', linewidth=2, label='Historical Data')
            ax2.set_title('Gold Volume Trend Over Time', fontsize=14, fontweight='bold')
            ax2.set_xlabel('Date')
            ax2.set_ylabel('Volume')
            ax2.grid(True, alpha=0.3)
            
            # 3. Price distribution
            ax3.hist(self.df['Price'], bins=50, color='gold', edgecolor='darkgoldenrod', alpha=0.7)
            ax3.set_title('Gold Price Distribution', fontsize=14, fontweight='bold')
            ax3.set_xlabel('Price (USD)')
            ax3.set_ylabel('Frequency')
            ax3.grid(True, alpha=0.3)
            
            # 4. Monthly price box plot
            monthly_data = [self.df[self.df['Month'] == month]['Price'].values for month in range(1, 13)]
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
        
        self.create_graph_window("Additional Analysis - Price Trends Over Time", plot_function)
    
    def show_price_prediction(self):
        """Show gold price prediction for next 10 years"""
        def plot_function(fig):
            plt.clf()
            
            # Prepare data for prediction
            df_sorted = self.df.sort_values('Date')
            
            # Simple linear trend prediction
            # Convert dates to numeric for regression
            df_sorted['Days'] = (df_sorted['Date'] - df_sorted['Date'].min()).dt.days
            
            # Fit linear regression
            from sklearn.linear_model import LinearRegression
            X = df_sorted['Days'].values.reshape(-1, 1)
            y = df_sorted['Price'].values
            
            model = LinearRegression()
            model.fit(X, y)
            
            # Generate future dates (next 10 years)
            last_date = df_sorted['Date'].max()
            future_dates = pd.date_range(start=last_date, periods=3650, freq='D')  # 10 years
            future_days = (future_dates - df_sorted['Date'].min()).days
            
            # Make predictions
            future_X = np.array(future_days).reshape(-1, 1)
            predictions = model.predict(future_X)
            
            # Plot historical data
            plt.plot(df_sorted['Date'], df_sorted['Price'], color='blue', linewidth=2, label='Historical Data')
            
            # Plot predictions
            plt.plot(future_dates, predictions, color='red', linewidth=2, linestyle='--', label='Predicted Trend')
            
            # Add confidence interval (simple approach)
            std_dev = np.std(df_sorted['Price'])
            plt.fill_between(future_dates, 
                           predictions - 2*std_dev, 
                           predictions + 2*std_dev, 
                           alpha=0.3, color='red', label='95% Confidence Interval')
            
            plt.title('Gold Price Prediction - Next 10 Years', fontsize=16, fontweight='bold', pad=20)
            plt.xlabel('Date', fontsize=12)
            plt.ylabel('Price (USD)', fontsize=12)
            plt.legend()
            plt.grid(True, alpha=0.3)
            plt.tight_layout()
            
            # Add prediction summary
            current_price = df_sorted['Price'].iloc[-1]
            predicted_price_10y = predictions[-1]
            price_change = ((predicted_price_10y - current_price) / current_price) * 100
            
            summary_text = f"""
            Prediction Summary:
            • Current Price: ${current_price:.2f}
            • Predicted Price (10 years): ${predicted_price_10y:.2f}
            • Expected Change: {price_change:+.1f}%
            • Model: Linear Trend Analysis
            • Note: This is a simplified prediction model
            """
            
            plt.figtext(0.5, 0.02, summary_text, ha='center', fontsize=10, 
                       bbox=dict(boxstyle="round,pad=0.5", facecolor="lightgray", alpha=0.8))
        
        self.create_graph_window("Gold Price Prediction - Next 10 Years", plot_function)

def main():
    root = tk.Tk()
    app = GoldAnalysisUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()
