import matplotlib
# Use a non-interactive backend to avoid starting a GUI (prevents Tcl/Tk errors
# when code runs in threads or on headless servers).
matplotlib.use('Agg')

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import sqlite3
from pathlib import Path
from textblob import TextBlob

def setup_dark_theme():
    """Set up dark theme for matplotlib"""
    plt.style.use('dark_background')
    sns.set_palette("husl")
    
def create_platform_stats_chart(db_path, output_path):
    """Create a visually appealing chart of platform statistics"""
    setup_dark_theme()
    
    # Connect to database
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    # Get platform counts
    cursor.execute("""
        SELECT platform, COUNT(*) as count 
        FROM social_media_posts 
        GROUP BY platform
        ORDER BY count DESC
    """)
    data = cursor.fetchall()
    platforms = [row[0] for row in data]
    counts = [row[1] for row in data]

    # close DB connection after fetching
    conn.close()

    # Create figure with transparent background
    plt.figure(figsize=(12, 6), facecolor='#121212')
    
    # Create bar plot with neon colors
    bars = plt.bar(platforms, counts, 
                   color=['#00ff9d', '#00ccff', '#ff00ff', '#ffff00'])
    
    # Customize the plot
    plt.title('Content Distribution Across Platforms', 
              color='#00ff9d', 
              fontsize=14, 
              pad=20)
    plt.xlabel('Platforms', color='#00ccff', fontsize=12)
    plt.ylabel('Number of Posts', color='#00ccff', fontsize=12)
    
    # Rotate x-axis labels
    plt.xticks(rotation=45, ha='right', color='white')
    plt.yticks(color='white')
    
    # Add value labels on top of bars
    for bar in bars:
        height = bar.get_height()
        plt.text(bar.get_x() + bar.get_width()/2., height,
                f'{int(height)}',
                ha='center', va='bottom', color='#00ff9d')

    # Customize grid
    plt.grid(True, alpha=0.1)
    
    # Add glow effect
    plt.gca().spines['bottom'].set_color('#00ccff')
    plt.gca().spines['top'].set_color('#00ccff')
    plt.gca().spines['left'].set_color('#00ccff')
    plt.gca().spines['right'].set_color('#00ccff')
    
    # Adjust layout and save
    plt.tight_layout()
    plt.savefig(output_path, 
                bbox_inches='tight',
                facecolor='#121212',
                edgecolor='none',
                dpi=300)
    plt.close()

def create_overall_stats_chart(db_path, output_path):
    """Create a chart showing overall statistics: Platforms, Posts, Users"""
    setup_dark_theme()
    
    # Connect to database
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    # Get counts
    cursor.execute("SELECT COUNT(DISTINCT platform) FROM social_media_posts")
    platforms_count = cursor.fetchone()[0]
    
    cursor.execute("SELECT COUNT(*) FROM social_media_posts")
    posts_count = cursor.fetchone()[0]
    
    cursor.execute("SELECT COUNT(DISTINCT username) FROM social_media_posts")
    users_count = cursor.fetchone()[0]
    
    conn.close()

    # Data
    labels = ['Platforms', 'Posts', 'Users']
    values = [platforms_count, posts_count, users_count]
    colors = ['#8b4513', '#228b22', '#daa520']  # Earthy colors

    # Create figure
    plt.figure(figsize=(8, 5), facecolor='#1a1a1a')
    
    # Create bar plot
    bars = plt.bar(labels, values, color=colors)
    
    # Customize
    plt.title('Overall OSINT Statistics', 
              color='#f5f5dc', 
              fontsize=14, 
              pad=20)
    plt.ylabel('Count', color='#daa520', fontsize=12)
    
    plt.xticks(color='#f5f5dc')
    plt.yticks(color='#f5f5dc')
    
    # Add value labels
    for bar in bars:
        height = bar.get_height()
        plt.text(bar.get_x() + bar.get_width()/2., height,
                f'{int(height)}',
                ha='center', va='bottom', color='#f5f5dc')

    # Customize grid and spines
    plt.grid(True, alpha=0.1, color='#daa520')
    plt.gca().spines['bottom'].set_color('#daa520')
    plt.gca().spines['top'].set_color('#daa520')
    plt.gca().spines['left'].set_color('#daa520')
    plt.gca().spines['right'].set_color('#daa520')
    
    # Adjust layout and save
    plt.tight_layout()
    plt.savefig(output_path, 
                bbox_inches='tight',
                facecolor='#1a1a1a',
                edgecolor='none',
                dpi=300)
    plt.close()
