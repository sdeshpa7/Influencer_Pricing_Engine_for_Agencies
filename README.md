# Influencer Pricing Engine

[![Watch the Demo](https://img.shields.io/badge/🎥-Watch_Video_Demo-blue?style=for-the-badge)](Influencer_Pricing_Engine.mp4)


The Influencer Pricing Engine is a data-driven system designed for agencies and brands to standardize creator costs and optimize campaign ROI. It leverages a **Value-Based Pricing (VBP)** methodology to calculate defensible rates that reflect the true market impact and performance potential of a creator.

## 🚀 Core Features

- **Value-Based Pricing (VBP) Framework**: A multi-dimensional model that moves beyond follower counts to calculate rates based on baseline market CPMs, category-specific scarcity premiums, and strategic quality scores.
- **Market Benchmarking**: Statistical analysis of market norms using a master roster of 2,000+ creators.
- **ROI & Efficiency Modeling**: Machine learning-based forecasting of ROAS and conversions.
- **Scenario Simulator**: Interactive budget allocation and cross-platform performance modeling.
- **Defensible Pricing Summaries**: Generates logic-based justifications for creator rates using the VBP framework.
- **Data Ingestion Pipeline**: Automated cleaning and standardization of disparate social platform datasets.

---

## 🛠 Tech Stack
- **Python 3.10+**: Core logic and modeling.
- **Streamlit**: Interactive agency-facing dashboard.
- **Scikit-learn**: Predictive ROI modeling.
- **Plotly**: Advanced data visualizations.
- **Pandas/NumPy**: Large-scale data manipulation and cleaning.

---

## 📈 Pricing Methodology: Value-Based Pricing (VBP)

The engine calculates creator rates using a **Value-Based Pricing** model. Instead of arbitrary flat fees, every rate is derived from market-standard baselines and adjusted for specific "Value Drivers."

### 1. Baseline Market CPMs
We start with the average cost of reaching 1,000 people (CPM) on each platform, reflecting current 2024/2025 market demand:
*   **YouTube**: **$25.00** (High production value and long-term shelf life)
*   **Instagram**: **$15.00** (Balanced visual impact and conversion intent)
*   **TikTok**: **$8.00** (High-velocity reach and rapid content consumption)

### 2. Value Multipliers (Premiums)
The baseline is then adjusted by three core "Value Levers":

*   **Category Niche (Scarcity Premium)**: High-value or hard-to-reach audiences command a premium.
    *   *Examples*: Finance (**1.8x**), Luxury (**1.6x**), Tech (**1.5x**).
*   **Campaign Objective (Complexity Adjustment)**:
    *   **Awareness** (1.0x): Standard reach.
    *   **Engagement** (1.3x): Strategic content designed for clicks/comments.
    *   **Conversion** (1.6x): ROI-focused content with high production complexity.
*   **Quality Score (Engagement Premium)**:
    *   Calculated relative to the industry benchmark of **3% engagement**.
    *   Creators with "super-fan" engagement can receive up to a **2.0x premium**, while lower engagement scores result in a quality discount.

### 3. Volume Adjustments
To reflect agency negotiation leverage, the model applies volume discounts for high-reach creators:
*   **Macro Influencers** (>500k followers): **10% discount**
*   **Mega Influencers** (>1M followers): **15% discount**

---

## 📊 Data Strategy

This project utilizes a **High-Fidelity Hybrid Data Model** to ensure both market realism and predictive depth:

### 1. Real-World Metadata (The Roster)
We utilize a master roster of **2,211 influencers** to provide an authentic foundation for market analysis.
*   **Instagram Data**: Sourced from niche outdoor and photography creator datasets (GitHub: `lankyclimber`).
*   **TikTok Data**: Sourced from the **Top 1000 TikTok Influencers** dataset (Kaggle: `prasertk`).
*   **YouTube Data**: Sourced from the **Global YouTube Statistics 2023** dataset (Kaggle: `nelgiriyewithana`).
*   **Usage**: This real-world metadata is the core driver for the **Value-Based Pricing Engine** and the **Market Benchmarker**, ensuring that "Fair Market Value" is calculated against actual creator populations.

### 2. Synthetic Performance Data (The ROI Layer)
Since actual campaign performance (ROI, ROAS, Conversions) is proprietary and protected by agency NDAs, we engineered a **Synthetic Performance Layer**.
*   **Why Synthetic?**: To enable the **ROIPredictor (Machine Learning)** to learn conversion patterns without violating data privacy.
*   **Methodology**: We generated 5,000 historical campaign records using industry-standard benchmarks for CTR (Click-Through Rate) and CVR (Conversion Rate), weighted by platform and creator niche.
*   **Usage**: This data is used exclusively to train the **Random Forest ROI Predictor**, allowing it to simulate realistic conversion outcomes for different budget scenarios.

---

## 🏃‍♂️ How to Run

1. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the Dashboard**:
   ```bash
   export PYTHONPATH=$PYTHONPATH:.
   streamlit run app/dashboard.py
   ```

---

## 📂 Project Structure
- `app/`: Streamlit dashboard UI.
- `src/models/`: Pricing, Benchmarking, and ROI logic.
- `src/data/`: Data ingestion, cleaning, and augmentation scripts.
- `processed/`: Standardized "Master Roster" and "Campaign History" (CSVs).
- `notebooks/`: Exploratory Data Analysis and Model Validation.

---
*Created for portfolio demonstration purposes.*
