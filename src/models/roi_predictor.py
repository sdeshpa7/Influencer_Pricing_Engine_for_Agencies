import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import LabelEncoder
import joblib
from pathlib import Path

class ROIPredictor:
    """
    Predictive ROI and effectiveness model.
    """
    
    def __init__(self, history_path="processed/campaign_history.csv"):
        self.history_path = Path(history_path)
        self.model = RandomForestRegressor(n_estimators=100, random_state=42)
        self.le_platform = LabelEncoder()
        self.le_objective = LabelEncoder()
        self._train_model()

    def _train_model(self):
        if not self.history_path.exists():
            print("No campaign history found. Training skipped.")
            return

        df = pd.read_csv(self.history_path)
        
        # Prepare Features
        # Using simple encoding for the portfolio demonstration
        X = df[['platform', 'objective', 'spend']].copy()
        X['platform'] = self.le_platform.fit_transform(X['platform'])
        X['objective'] = self.le_objective.fit_transform(X['objective'])
        
        y = df['conversions']
        
        self.model.fit(X, y)
        print("ROI Predictor model trained successfully.")

    def predict_conversions(self, spend, platform, objective):
        """
        Predicts conversion volume for a given investment.
        """
        # Encode inputs
        try:
            plat_enc = self.le_platform.transform([platform])[0]
            obj_enc = self.le_objective.transform([objective])[0]
        except ValueError:
            return 0 # Unknown category
            
        prediction = self.model.predict([[plat_enc, obj_enc, spend]])[0]
        return round(prediction, 0)

    def run_scenario(self, total_budget, platform_mix):
        """
        Simulates different budget allocation scenarios.
        
        platform_mix: dict e.g. {'Instagram': 0.5, 'TikTok': 0.5}
        """
        results = []
        for platform, weight in platform_mix.items():
            plat_spend = total_budget * weight
            # Assume conversion objective for scenario planning
            pred_conv = self.predict_conversions(plat_spend, platform, 'Conversion')
            results.append({
                'platform': platform,
                'spend': plat_spend,
                'predicted_conversions': pred_conv,
                'predicted_roas': round((pred_conv * 50.0) / plat_spend, 2) if plat_spend > 0 else 0
            })
            
        return results

if __name__ == "__main__":
    # Test Prediction
    predictor = ROIPredictor()
    conv = predictor.predict_conversions(5000, 'Instagram', 'Conversion')
    print(f"Predicted Conversions for $5000 IG Campaign: {conv}")
    
    # Test Scenario
    scenario = predictor.run_scenario(10000, {'Instagram': 0.7, 'TikTok': 0.3})
    print(f"Scenario Results: {scenario}")
