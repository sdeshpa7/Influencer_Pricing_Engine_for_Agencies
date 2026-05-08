import pandas as pd
import numpy as np
from pathlib import Path
from src.models.pricing_engine import PricingEngine

def augment_data(roster_path="processed/master_roster.csv", num_campaigns=5000):
    df = pd.read_csv(roster_path)
    engine = PricingEngine()
    
    campaigns = []
    
    # Randomly select influencers for campaigns
    selected_indices = np.random.choice(df.index, size=num_campaigns)
    
    for idx in selected_indices:
        influencer = df.loc[idx]
        platform = influencer['platform']
        followers = influencer['followers']
        category = influencer['category']
        
        # 1. Determine Campaign Objective
        objective = np.random.choice(['Awareness', 'Engagement', 'Conversion'], p=[0.4, 0.4, 0.2])
        
        # 2. Calculate Spend (using our engine)
        spend = engine.calculate_rate(followers, platform, category, objective)
        
        # 3. Simulate Reach/Impressions (Spend / CPM * 1000)
        # CPM varies by platform and category
        avg_cpm = engine.BASE_CPMS.get(platform, 15.0)
        impressions = int((spend / avg_cpm) * 1000 * np.random.uniform(0.8, 1.5))
        
        # 4. Simulate Engagement (Clicks/Likes)
        # Engagement rate varies by platform and tier
        base_er = 0.03 # 3%
        if influencer['tier'] in ['Nano', 'Micro']: base_er = 0.07
        elif influencer['tier'] == 'Mega': base_er = 0.015
        
        engagements = int(impressions * base_er * np.random.uniform(0.5, 2.0))
        
        # 5. Simulate Conversions (Sales) - Higher for Conversion objective
        cvr = 0.005 # 0.5% base
        if objective == 'Conversion': cvr = 0.02
        
        conversions = int(engagements * cvr * np.random.uniform(0.1, 3.0))
        
        # 6. Calculate Efficiency Metrics
        cpe = round(spend / engagements, 2) if engagements > 0 else 0
        roas = round((conversions * 50.0) / spend, 2) if spend > 0 else 0 # Assume $50 per conversion
        
        campaigns.append({
            'handle': influencer['handle'],
            'platform': platform,
            'objective': objective,
            'spend': spend,
            'impressions': impressions,
            'engagements': engagements,
            'conversions': conversions,
            'cpe': cpe,
            'roas': roas
        })
        
    campaign_df = pd.DataFrame(campaigns)
    output_path = Path("processed/campaign_history.csv")
    campaign_df.to_csv(output_path, index=False)
    print(f"Synthetic Campaign History created at {output_path} with {len(campaign_df)} records.")

if __name__ == "__main__":
    augment_data()
