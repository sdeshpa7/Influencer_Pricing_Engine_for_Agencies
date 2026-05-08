import pandas as pd
import numpy as np
from src.models.pricing_engine import PricingEngine

class Benchmarker:
    """
    Develops influencer rate benchmarking models.
    """
    
    def __init__(self, roster_path="processed/master_roster.csv"):
        self.df = pd.read_csv(roster_path)
        self.engine = PricingEngine()
        self._precompute_market_norms()

    def _precompute_market_norms(self):
        """
        Calculates the Fair Market Value (FMV) for everyone in the roster
        to establish a baseline distribution.
        """
        # Apply standard Awareness/General baseline for benchmarking
        self.df['fmv'] = self.df.apply(
            lambda x: self.engine.calculate_rate(x['followers'], x['platform'], x['category']), 
            axis=1
        )
        
    def get_market_stats(self, platform, tier):
        """
        Returns statistical norms (Mean, Median, StdDev) for a specific platform and tier.
        """
        subset = self.df[(self.df['platform'] == platform) & (self.df['tier'] == tier)]
        if subset.empty:
            return None
        
        return {
            'mean': subset['fmv'].mean(),
            'median': subset['fmv'].median(),
            'std': subset['fmv'].std(),
            'count': len(subset)
        }

    def benchmark_price(self, proposed_price, followers, platform, category='General'):
        """
        Compares a proposed price against the market distribution.
        """
        fmv = self.engine.calculate_rate(followers, platform, category)
        
        diff_pct = ((proposed_price - fmv) / fmv) * 100
        
        status = "Fair Market"
        if diff_pct > 20: status = "Overpriced"
        elif diff_pct < -20: status = "Great Value"
        
        return {
            'fmv': fmv,
            'variance_pct': round(diff_pct, 2),
            'status': status
        }

if __name__ == "__main__":
    # Test Benchmarking
    bm = Benchmarker()
    stats = bm.get_market_stats('Instagram', 'Mid-Tier')
    print(f"Market Stats for Mid-Tier IG: {stats}")
    
    analysis = bm.benchmark_price(2500, 100_000, 'Instagram', 'Tech')
    print(f"Benchmark Analysis for $2500 (100k IG Tech): {analysis}")
