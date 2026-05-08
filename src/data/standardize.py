import pandas as pd
import numpy as np
from pathlib import Path

def clean_followers(val):
    """Converts various string formats of followers to integer."""
    if pd.isna(val):
        return 0
    if isinstance(val, (int, float)):
        return int(val)
    
    val = str(val).upper().replace(',', '')
    if 'M' in val:
        return int(float(val.replace('M', '')) * 1_000_000)
    if 'K' in val:
        return int(float(val.replace('K', '')) * 1_000)
    
    try:
        return int(float(val))
    except ValueError:
        return 0

def standardize_data():
    raw_dir = Path("data/raw")
    processed_dir = Path("processed")
    processed_dir.mkdir(exist_ok=True)

    rosters = []

    # 1. Standardize Instagram
    ig_path = raw_dir / "instagram_influencers.csv"
    if ig_path.exists():
        # Note: Previous check showed IG data might have some formatting quirks (header vs data)
        # We'll use low_memory=False and handle the specific columns found earlier
        df_ig = pd.read_csv(ig_path)
        # Check if columns match our previous head view: Username, Followers (thousands), Demographic
        # Based on previous view_file, columns were: Username, Demographic, Followers (thousands)...
        ig_standard = pd.DataFrame({
            'platform': 'Instagram',
            'handle': df_ig['Username'],
            'followers': df_ig['Followers (thousands)'].apply(lambda x: clean_followers(x) * 1000),
            'category': df_ig['Demographic'].fillna('General'),
            'name': df_ig['Username']
        })
        rosters.append(ig_standard)
        print(f"Standardized {len(ig_standard)} Instagram records.")

    # 2. Standardize TikTok
    tt_path = raw_dir / "tiktok_top_1000.csv"
    if tt_path.exists():
        df_tt = pd.read_csv(tt_path)
        tt_standard = pd.DataFrame({
            'platform': 'TikTok',
            'handle': df_tt['Account'],
            'followers': df_tt['Subscribers count'].apply(clean_followers),
            'category': 'General', # TikTok dataset didn't have explicit category
            'name': df_tt['Title']
        })
        rosters.append(tt_standard)
        print(f"Standardized {len(tt_standard)} TikTok records.")

    # 3. Standardize YouTube
    yt_path = raw_dir / "Global YouTube Statistics.csv"
    if yt_path.exists():
        # YouTube data had: Youtuber, subscribers, category
        df_yt = pd.read_csv(yt_path, encoding='latin-1') # YouTube often has special chars
        yt_standard = pd.DataFrame({
            'platform': 'YouTube',
            'handle': df_yt['Youtuber'],
            'followers': df_yt['subscribers'].apply(clean_followers),
            'category': df_yt['category'].fillna('General'),
            'name': df_yt['Title']
        })
        rosters.append(yt_standard)
        print(f"Standardized {len(yt_standard)} YouTube records.")

    # Merge and Save
    if rosters:
        master_roster = pd.concat(rosters, ignore_index=True)
        # Drop duplicates based on handle/platform
        master_roster = master_roster.drop_duplicates(subset=['platform', 'handle'])
        
        # Add 'Tier' based on followers
        def get_tier(f):
            if f < 10_000: return 'Nano'
            if f < 50_000: return 'Micro'
            if f < 500_000: return 'Mid-Tier'
            if f < 1_000_000: return 'Macro'
            return 'Mega'
        
        master_roster['tier'] = master_roster['followers'].apply(get_tier)
        
        output_path = processed_dir / "master_roster.csv"
        master_roster.to_csv(output_path, index=False)
        print(f"Master Roster created at {output_path} with {len(master_roster)} influencers.")
    else:
        print("No raw data files found to standardize.")

if __name__ == "__main__":
    standardize_data()
