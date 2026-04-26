import pandas as pd
import os

script_dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(script_dir, 'spotify_top_1000_tracks.csv')

try:
    df = pd.read_csv(file_path)
    # Finding the artist column even if the name is slightly different
    artist_col = [col for col in df.columns if 'artist' in col.lower()][0]
    top_artist = df[artist_col].value_counts().head(1)
    
    print(f"16. Most Frequent Artist: {top_artist.index[0]}")
    print(f"17. Track Count for Artist: {top_artist.values[0]}")
    print("✅ Table data complete!")
except Exception as e:
    print(f"Error: {e}")
