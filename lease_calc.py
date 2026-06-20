import streamlit as st

# Force a wide layout to maximize screen real estate
st.set_page_config(page_title="Lease Calculator", page_icon="🚗", layout="wide")

st.title("🚗 Compact Auto Lease Calculator")

# Main layout: 3 side-by-side columns to prevent vertical scrolling
col1, col2, col3 = st.columns([1.1, 1.1, 1.3])

# --- COLUMN 1: VEHICLE PRICING ---
with col1:
    st.subheader("💰 Vehicle Costs")
    msrp = st.number_input("MSRP ($)", min_value=0.0, value=45000.0, step=500.0)
    dealer_discount = st.number_input("Dealer Discount ($)", min_value=0.0, value=3000.0, step=100.0)
    down_payment = st.number_input("Down Payment ($)", min_value=0.0, value=2500.0, step=100.0)
    sales_tax_pct = st.number_input("Sales Tax (%)", min_value=0.0, max_value=20.0, value=7.0, step=0.1)

# --- COLUMN 2: LEASE TERMS & RATES ---
with col2:
    st.subheader("⏱️ Lease Terms")
    lease_term = st.selectbox("Term (Months)", [24, 36, 39, 42, 48], index=1)
    residual_pct = st.slider("Residual Value (%)", min_value=30, max_value=80, value=60, step=1)
    
    st.markdown("**Finance Rate (Enter either one)**")
    rate_type = st.radio("Choose input type:", ["Money Factor", "APR (%)"], horizontal=True, label_visibility="collapsed")
    
    # Dual-input logic
    if rate_type == "Money Factor":
        money_factor = st.number_input("Money Factor", min_value=0.0, max_value=0.02, value=0.0025, format="%.5f", step=0.0001)
        apr = money_factor * 2400
        st.caption(f"➡️ Equivalent APR: **{apr:.2f}%**")
    else:
        apr = st.number_input("APR (%)", min_value=0.0, max_value=50.0, value=6.0, step=0.1)
        money_factor = apr / 2400
        st.caption(f"➡️ Equivalent Money Factor: **{money_factor:.5f}**")

# --- CALCULATION LOGIC ---
cap_cost = msrp - dealer_discount - down_payment
residual_value = msrp * (residual_pct / 100.0)

# --- COLUMN 3: RESULTS BREAKDOWN ---
with col3:
    st.subheader("📊 Payment Breakdown")
    
    if cap_cost < residual_value:
        st.error("Adjusted Cap Cost is less than Residual Value. Please check your inputs.")
    else:
        # Calculations
        depreciation_fee = (cap_cost - residual_value) / lease_term
        finance_fee = (cap_cost + residual_value) * money_factor
        base_payment = depreciation_fee + finance_fee
        monthly_tax = base_payment * (sales_tax_pct / 100.0)
        total_monthly_payment = base_payment + monthly_tax

        # High-impact Total Box
        st.success(f"### **Monthly Payment: ${total_monthly_payment:,.2f}**")
        
        # Itemized Summary Table
        st.markdown(
            f"""
            | Item | Amount |
            | :--- | :--- |
            | **Gross Cap Cost (MSRP)** | ${msrp:,.2f} |
            | **Adjusted Cap Cost** | ${cap_cost:,.2f} |
            | **Residual Value ({residual_pct}%)** | ${residual_value:,.2f} |
            | **Depreciation / mo** | ${depreciation_fee:,.2f} |
            | **Rent Charge (Finance) / mo** | ${finance_fee:,.2f} |
            | **Sales Tax / mo** | ${monthly_tax:,.2f} |
            """
        )