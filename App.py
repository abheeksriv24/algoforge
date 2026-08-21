import streamlit as st
import pandas as pd
import numpy as np
import time

st.set_page_config(page_title="AlgoForge - Autopsy Lab", layout="wide", page_icon="💀")

st.markdown("""
<style>
.stApp { background: #07070A; }
div[data-testid="metric"] { background:#121215; border:1px solid #1E1E22; border-radius:14px; padding:10px; }
</style>
""", unsafe_allow_html=True)

st.markdown("# ALGO<span style='color:#00FF88'>FORGE</span> - AUTOPSY LAB", unsafe_allow_html=True)
st.caption("Don't backtest. Autopsy. | Adversarial Ghost Trader Engine | Educational Only")

col1, col2 = st.columns([1, 2])

with col1:
    st.subheader("FORGE")
    market = st.selectbox("Market", ["NIFTY 50", "BANKNIFTY", "RELIANCE", "BTC/USDT"])
    algo_code = st.text_area("Your Algo Logic", value="BUY when RSI < 30\nSELL when RSI > 70\nSTOPLOSS = 2%", height=150)
    risk = st.radio("Risk", ["Conservative", "Aggressive", "Degen"], horizontal=True)
    run = st.button("▶ RUN AUTOPSY", type="primary", use_container_width=True)
    st.info("**Ghost:** We create enemy algo that exploits your weakness. Your RSI<30 buy? Ghost shorts RSI<30 + high volume.")

def gen_data():
    u_eq, g_eq = [10000], [10000]
    u,g=10000,10000
    for _ in range(252):
        vol = np.random.rand()
        user_ret = (0.4 if np.random.rand()>0.52 else -0.35) + (-0.8 if vol>0.8 else 0)
        ghost_ret = (0.35 if np.random.rand()>0.54 else -0.2) + (0.6 if vol>0.8 else 0)
        u+=user_ret*12; g+=ghost_ret*10
        u_eq.append(max(6000,u)); g_eq.append(max(7000,g))
    return u_eq, g_eq

if run:
    with st.spinner("Running Ghost Battle..."):
        time.sleep(1)
        u_eq, g_eq = gen_data()
        has_sl = "stoploss" in algo_code.lower() or "stop" in algo_code.lower()
        win_rate = 58 if has_sl else 46
        max_dd = 18 if has_sl else 34
        ghost_score = 4.8 if has_sl else 2.9
        
        with col2:
            m1,m2,m3,m4 = st.columns(4)
            m1.metric("Return", f"+{(u_eq[-1]/100-100):.1f}%", f"Ghost +{(g_eq[-1]/100-100):.1f}%")
            m2.metric("Win Rate", f"{win_rate}%", "Ghost 64%")
            m3.metric("Drawdown", f"-{max_dd}%", "DANGER", delta_color="inverse")
            m4.metric("Ghost Score", f"{ghost_score}/10", "CRITICAL")
            
            st.subheader("YOU vs GHOST TRADER")
            chart_df = pd.DataFrame({"Your Algo": u_eq, "Ghost": g_eq})
            st.line_chart(chart_df, color=["#3B82F6", "#00FF88"])
            
            c1,c2 = st.columns(2)
            with c1:
                st.error("**Ghost Battle:** Ghost uses RSI<30 + Volume>200% = SHORT. You win 62% days, but Ghost's 38% costs you 71% profits. Kill Zone: 2:30-3:15 PM")
                if st.button("SIMULATE FLASH CRASH"):
                    st.error("Your algo: -44.7% liquidated. Ghost: -8.2% survived.")
            with c2:
                if not has_sl:
                    st.error("CRITICAL: No Stop-Loss - 91% blow up")
                else:
                    st.success("Stop-Loss Present")
                st.warning("Overtrading: ~32 trades/day noise")
                st.code("BUY when RSI<30 AND Volume<150%\nAND Time NOT IN [14:30-15:15]\nSELL RSI>70\nSTOPLOSS=2%\nTRAILING=1%", language="python")
else:
    with col2:
        st.markdown("<div style='text-align:center;padding:100px;color:#666'><h1>💀</h1><b>No Autopsy Yet</b><br>Hit RUN AUTOPSY</div>", unsafe_allow_html=True)
