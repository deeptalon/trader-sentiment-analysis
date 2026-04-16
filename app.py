import streamlit as st
import pandas as pd
import numpy as np
import pickle
import matplotlib.pyplot as plt

st.set_page_config(page_title="Trading AI Dashboard", layout="wide")


@st.cache_resource
def load_model():
    with open("model.pkl", "rb") as f:
        return pickle.load(f)


model = load_model()

st.title("Trading Behavior Intelligence Dashboard")
st.markdown("Predict whether a trader will be **Profitable or Not** using ML")

st.sidebar.header("Input Features")

win_rate = st.sidebar.slider("Win Rate", 0.0, 1.0, 0.5)
trade_size = st.sidebar.number_input("Avg Trade Size", value=500.0)
long_ratio = st.sidebar.slider("Long Ratio", 0.0, 1.0, 0.5)
trades = st.sidebar.number_input("Number of Trades", value=10)
volume = st.sidebar.number_input("Total Volume", value=5000.0)
fee = st.sidebar.number_input("Total Fee", value=50.0)
volatility = st.sidebar.number_input("Volatility", value=200.0)

consistency = volatility
avg_trade_value = volume / trades if trades > 0 else 0.0

# Derived features
log_volume = np.log1p(volume)
log_trades = np.log1p(trades)

# Sentiment selection
classification = st.sidebar.selectbox(
    "Market Sentiment",
    ["Extreme Greed", "Fear", "Greed", "Neutral"]
)


classification_dict = {
    "classification_Extreme Greed": 0,
    "classification_Fear": 0,
    "classification_Greed": 0,
    "classification_Neutral": 0
}
classification_dict[f"classification_{classification}"] = 1


input_data = {
    "win_rate": win_rate,
    "trade_size": trade_size,
    "long_ratio": long_ratio,
    "trades": trades,
    "volume": volume,
    "fee": fee,
    "volatility": volatility,
    "consistency": consistency,
    "avg_trade_value": avg_trade_value,
    "log_volume": log_volume,
    "log_trades": log_trades,
}
input_data.update(classification_dict)

input_df = pd.DataFrame([input_data])

if st.button("Predict"):
    prediction = model.predict(input_df)[0]
    probability = model.predict_proba(input_df)[0]

    st.subheader("Prediction Result")

    if prediction == 1:
        st.success("Profitable Trader")
    else:
        st.error("Not Profitable")

    st.write(f"Probability — Loss: {probability[0]:.2%} | Profit: {probability[1]:.2%}")

st.subheader("Feature Importance")

importance = pd.Series(model.feature_importances_, index=input_df.columns)
importance = importance.sort_values()

fig, ax = plt.subplots()
importance.plot(kind="barh", ax=ax)
ax.set_title("Feature Importance")
st.pyplot(fig)
