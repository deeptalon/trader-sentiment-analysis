# Trader Performance vs Market Sentiment Analysis

## Overview
This project investigates the relationship between market sentiment (Fear & Greed Index) and trader behavior on Hyperliquid.

The objective is to identify how sentiment influences trading performance, risk-taking, and decision-making, and to derive actionable strategies for improved trading outcomes.

---

## Dataset

### 1. Market Sentiment Dataset
- Features: `date`, `classification` (Fear, Greed, Neutral, Extreme)
- Represents overall market psychology

### 2. Trader Activity Dataset
- Features include:
  - `account`, `size_usd`, `side`, `closed_pnl`, `timestamp`, etc.
- Captures trade-level execution data

---

## Methodology

### 1. Data Preparation
- Cleaned and validated datasets (no missing values or duplicates)
- Standardized datetime formats
- Aligned datasets on a **daily level**
- Merged sentiment data with trade data

---

### 2. Feature Engineering

Constructed a comprehensive feature set across multiple dimensions:

#### Performance Metrics
- Daily PnL per trader
- Profitability label (PnL > 0)

#### Behavioral Metrics
- Win rate
- Average trade size
- Long/short ratio
- Trade frequency (trades per day)

#### Risk Metrics
- PnL volatility (standard deviation)

#### Activity Metrics
- Total traded volume
- Log-transformed features (to reduce skewness)

#### Market Context
- One-hot encoded sentiment (Fear/Greed/Neutral)

---

### 3. Analytical Approach

The analysis focuses on:

- Comparing trader performance across sentiment regimes  
- Identifying behavioral shifts under Fear vs Greed  
- Segmenting traders based on risk and consistency  

---

## Key Insights

1. **Higher profitability during Fear phases**  
   Traders tend to perform better in risk-averse environments, indicating disciplined decision-making.

2. **Performance degradation during Greed phases**  
   Increased optimism leads to overtrading and reduced efficiency.

3. **Risk-return imbalance in high-volatility traders**  
   Traders with high volatility exhibit unstable performance despite occasional large gains.

---

## Strategy Recommendations

- **Reduce leverage exposure during Greed phases** to mitigate downside risk  
- **Adopt selective trading strategies during Fear phases** to capitalize on disciplined setups  
- **Prioritize consistency over aggressive positioning**, especially for high-frequency traders  

---

## Predictive Modeling

A machine learning model was developed to predict trader profitability.

- **Model**: Random Forest Classifier  
- **Target**: Profitability (binary classification)  

### Features Used:
- Behavioral: win rate, trade size, long ratio  
- Activity: trade frequency, volume  
- Risk: volatility  
- Market sentiment: encoded classification  

### Key Outcome:
The model demonstrates that **both trader behavior and market sentiment are significant predictors of profitability**, highlighting the importance of risk-adjusted strategies.

---

## Interactive Dashboard

A lightweight Streamlit dashboard enables:

- Exploration of sentiment vs performance  
- Visualization of key metrics  
- Real-time profitability prediction  

## Dataset
Due to size limitations, the full dataset is not included in this repository.

you can download it fron the following lnks:

- Fear & Greed Index Dataset: https://drive.google.com/file/d/1PgQC0tO8XN-wqkNyghWc_-mnrYv_nhSf/view?usp=sharing

- Historical Trading Data: https://drive.google.com/file/d/1IAfLZwu6rJzyWKgBToqwSmmVYU6VbjVs/view?usp=sharing

### Run the app:
```bash
streamlit run app.py