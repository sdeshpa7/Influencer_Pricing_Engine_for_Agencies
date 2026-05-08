import pandas as pd
import numpy as np

class PricingEngine:
    """
    Implements standardized, data-driven influencer pricing frameworks.
    """
    
    # Industry Benchmarks (Base CPMs) - Estimations for 2024/2025
    BASE_CPMS = {
        'Instagram': 15.0,
        'TikTok': 8.0,
        'YouTube': 25.0
    }
    
    # Category Multipliers
    CATEGORY_MULTIPLIERS = {
        'Tech': 1.5,
        'Luxury': 1.6,
        'Finance': 1.8,
        'Beauty': 1.2,
        'Fashion': 1.1,
        'Gaming': 0.9,
        'Entertainment': 1.0,
        'General': 1.0
    }
    
    # Objective Multipliers
    OBJECTIVE_MULTIPLIERS = {
        'Awareness': 1.0,    # Focus on Reach
        'Engagement': 1.3,   # Focus on Clicks/Likes
        'Conversion': 1.6    # Focus on ROI/Sales
    }

    def __init__(self):
        pass

    def calculate_rate(self, followers, platform, category='General', objective='Awareness', engagement_rate=0.03):
        """
        Calculates a 'Defensible Rate' for an influencer post.
        
        Logic:
        1. Start with Base CPM per platform.
        2. Adjust for Category (Niche value).
        3. Adjust for Objective (Complexity/Value).
        4. Adjust for Engagement Rate (Quality Score).
        """
        
        base_cpm = self.BASE_CPMS.get(platform, 10.0)
        cat_mult = self.CATEGORY_MULTIPLIERS.get(category, 1.0)
        obj_mult = self.OBJECTIVE_MULTIPLIERS.get(objective, 1.0)
        
        # Quality Score Adjustment: 
        # Benchmark engagement is ~3%. If higher, apply premium. If lower, apply discount.
        quality_score = 1.0 + (engagement_rate - 0.03) * 5.0 
        quality_score = max(0.5, min(quality_score, 2.0)) # Cap between 0.5x and 2x
        
        # Calculate Rate: (Followers / 1000) * CPM * Multipliers
        rate = (followers / 1000.0) * base_cpm * cat_mult * obj_mult * quality_score
        
        # Apply Tier-based Volume Discount (Economy of Scale)
        if followers > 1_000_000:
            rate *= 0.85 # 15% discount for Mega influencers (negotiation leverage)
        elif followers > 500_000:
            rate *= 0.90
            
        return round(rate, 2)

    def generate_defensible_logic(self, followers, platform, category, objective, rate, engagement_rate=0.03):
        """
        Generates a text summary explaining the math behind the price.
        """
        base_cpm = self.BASE_CPMS.get(platform, 10.0)
        cat_mult = self.CATEGORY_MULTIPLIERS.get(category, 1.0)
        
        # Calculate quality impact for text summary
        quality_score = 1.0 + (engagement_rate - 0.03) * 5.0
        quality_score = max(0.5, min(quality_score, 2.0))
        
        logic = f"The proposed rate of ${rate:,.2f} for this {platform} creator is driven by:\n"
        logic += f"- Base Market CPM of ${base_cpm} for {platform}.\n"
        
        if cat_mult > 1.0:
            logic += f"- A {int((cat_mult-1)*100)}% premium for the high-value {category} niche.\n"
        
        if objective != 'Awareness':
            obj_mult = self.OBJECTIVE_MULTIPLIERS.get(objective, 1.0)
            logic += f"- A {int((obj_mult-1)*100)}% adjustment for {objective} campaign complexity.\n"
            
        if quality_score > 1.0:
            logic += f"- A {int((quality_score-1)*100)}% Quality Premium for above-average engagement ({engagement_rate*100:.1f}%).\n"
        elif quality_score < 1.0:
            logic += f"- A {int((1-quality_score)*100)}% Quality Discount for below-average engagement ({engagement_rate*100:.1f}%).\n"
        
        return logic

if __name__ == "__main__":
    # Quick Test
    engine = PricingEngine()
    test_rate = engine.calculate_rate(100_000, 'Instagram', 'Tech', 'Conversion')
    print(f"Test Rate for 100k IG Tech/Conversion: ${test_rate}")
    print(engine.generate_defensible_logic(100_000, 'Instagram', 'Tech', 'Conversion', test_rate))
