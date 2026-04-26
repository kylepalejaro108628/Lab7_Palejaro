import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import os
from matplotlib.animation import FuncAnimation

# --- 1. USER CONFIGURATION ---
student_name = "Kyle Andrew Palejaro"
student_id = "20250368"
id_num = int(student_id[-3:])

# FIXED: Removed spaces inside the format specifiers
color_bar = f"#{ (id_num*7)%256:02x}{(id_num*3)%256:02x}{(id_num*5)%256:02x}"
color_line = f"#{ (id_num*2)%256:02x}{(id_num*9)%256:02x}{(id_num*4)%256:02x}"

# --- 2. DATA LOADING (SMART PATH) ---
# This automatically finds the folder where this script is saved
script_dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(script_dir, 'spotify_top_1000_tracks.csv')

try:
    df = pd.read_csv(file_path)
    
    # Preprocessing for Lab 7 requirements
    df['release_date'] = pd.to_datetime(df['release_date'], errors='coerce')
    df['year'] = df['release_date'].dt.year
    
    # Ensure duration is in minutes
    if 'duration_ms' in df.columns:
        df['duration_min'] = df['duration_ms'] / 60000
    
    # Remove empty values to prevent graph errors
    df = df.dropna(subset=['year', 'popularity', 'duration_min'])
    print(f"✅ Success! Loading from: {script_dir}")
    print("Dataset loaded and cleaned successfully!")
except Exception as e:
    print(f"❌ Error: {e}")
    print(f"Check your folder: {script_dir}")
    print("Make sure 'spotify_top_1000_tracks.csv' is inside that specific folder.")
    exit()

# --- 3. PAGE 18: YEARLY VS CUMULATIVE RELEASES ---
def plot_yearly_stats():
    yearly_counts = df.groupby('year').size().reset_index(name='count')
    yearly_counts['cumulative'] = yearly_counts['count'].cumsum()

    fig, ax1 = plt.subplots(figsize=(10, 6))

    # Bar chart (Yearly Count)
    ax1.bar(yearly_counts['year'], yearly_counts['count'], color=color_bar, alpha=0.7, label='Yearly Count')
    ax1.set_xlabel('Year')
    ax1.set_ylabel('Number of Songs Released', color=color_bar)

    # Line chart (Cumulative Total)
    ax2 = ax1.twinx()
    ax2.plot(yearly_counts['year'], yearly_counts['cumulative'], color=color_line, linewidth=3, label='Cumulative')
    ax2.set_ylabel('Cumulative Total', color=color_line)

    plt.title(f"{student_name} ({student_id})\nLab 7: Yearly and Cumulative Song Releases")
    plt.grid(axis='y', linestyle='--', alpha=0.3)
    plt.show()

# --- 4. PAGE 19: ANIMATED DENSITY MAP ---
def animate_density():
    fig, ax = plt.subplots(figsize=(8, 6))
    years = sorted(df['year'].unique())

    def update(year):
        ax.clear()
        data_year = df[df['year'] == year]
        if not data_year.empty:
            # Hexbin density map as requested by the manual
            ax.hexbin(data_year['duration_min'], data_year['popularity'], 
                      gridsize=15, cmap='magma', mincnt=1)
        ax.set_xlim(0, 10) 
        ax.set_ylim(0, 100)
        ax.set_title(f"{student_name} ({student_id})\nDensity Map (Year: {int(year)})")
        ax.set_xlabel("Duration (min)")
        ax.set_ylabel("Popularity")

    ani = FuncAnimation(fig, update, frames=years, interval=200, repeat=False)
    plt.show()

# --- EXECUTION ---
if __name__ == "__main__":
    plot_yearly_stats()
    animate_density()
