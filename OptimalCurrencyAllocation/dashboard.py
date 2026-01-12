import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import numpy as np
from datetime import datetime, timedelta

# Page configuration
#st.set_page_config(
    #page_title="Currency Portfolio Dashboard",
    #layout="wide",
    #initial_sidebar_state="expanded",
#)

# Initialize session state with default values if they don't exist
if 'portfolio_value' not in st.session_state:
    st.session_state.portfolio_value = 10000  # Default value
if 'portfolio_allocation' not in st.session_state:
    st.session_state.portfolio_allocation = {
        'USD': 0.4,  # 40% USD
        'EUR': 0.3,  # 30% EUR
        'GBP': 0.2,  # 20% GBP
        'ZAR': 0.1   # 10% ZAR
    }
if 'investment_decision' not in st.session_state:
    st.session_state.investment_decision = None  # Default value
if 'current_page' not in st.session_state:
    st.session_state.current_page = "dashboard"
if 'expected_return' not in st.session_state:
    st.session_state.expected_return = st.session_state.portfolio_value * 0.08  # Default 8% return
if 'portfolio_status' not in st.session_state:
    st.session_state.portfolio_status = None  # Track if user has chosen to proceed or hold
if 'detailed_allocation' not in st.session_state:
    # Default detailed allocation if not provided from recommendations page
    detailed_data = []
    for currency, allocation in st.session_state.portfolio_allocation.items():
        amount = st.session_state.portfolio_value * allocation
        detailed_data.append({
            "Currency": currency,
            "Amount": f"${amount:,.2f}",
            "Allocation (%)": f"{allocation * 100:.1f}%"
        })
    st.session_state.detailed_allocation = pd.DataFrame(detailed_data)

# Functions for button actions
def proceed_with_investment():
    st.session_state.portfolio_status = "Proceeded"
    st.success("Investment decision confirmed! Portfolio has been established.")
    
def hold_investment():
    st.session_state.portfolio_status = "On Hold"
    st.info("Portfolio is on hold. You can return to recommendations for adjustments.")

def go_to_recommendations():
    st.session_state.current_page = "recommendations"

# Helper function to convert view period to days
def view_period_to_days(period):
    if period == "1 Month":
        return 30
    elif period == "3 Months":
        return 90
    elif period == "6 Months":
        return 180
    elif period == "1 Year":
        return 365
    else:  # All Time
        return 365 * 2  # Default to 2 years for "All Time"

# Main Dashboard
def main():
    # Check if we should be on this page
    if st.session_state.current_page != "dashboard":
        if st.session_state.current_page == "recommendations":
            # Import and run recommendations page
            import recommendations
            recommendations.main()
            return
    
    st.title("Currency Portfolio Dashboard")

    # Sidebar for filtering and options
    with st.sidebar:
        st.header("Dashboard Settings")
        
        # Time period selection
        time_period = st.selectbox(
            "View Period",
            ["1 Month", "3 Months", "6 Months", "1 Year", "All Time"],
            index=3  # Default to 1 Year
        )
        
        # Extract risk profile from investment decision if available
        risk_profile = "Moderate"  # Default
        # Safely check if investment_decision exists and has a value
        if "investment_decision" in st.session_state and st.session_state.investment_decision:
            decision_parts = st.session_state.investment_decision.split()
            if decision_parts and decision_parts[0] in ["Conservative", "Moderate", "Aggressive"]:
                risk_profile = decision_parts[0]
        
        st.info(f"Current Risk Profile: **{risk_profile}**")
        
        # Display portfolio status if available
        if "portfolio_status" in st.session_state and st.session_state.portfolio_status:
            status_color = "success" if st.session_state.portfolio_status == "Proceeded" else "warning"
            st.markdown(f"<div style='padding: 10px; border-radius: 5px; background-color: {'green' if status_color == 'success' else 'orange'}; color: white;'><strong>Status:</strong> {st.session_state.portfolio_status}</div>", unsafe_allow_html=True)

    # Display Investment Decision (if available)
    if "investment_decision" in st.session_state and st.session_state.investment_decision:
        st.success(f"Your current investment strategy is: **{st.session_state.investment_decision}**")
    
    # Top Section: Key Metrics
    st.header("Portfolio Overview")
    
    col1, col2, col3 = st.columns(3)

    with col1:
        # Total Investment Amount
        st.metric(
            "Total Investment",
            f"${st.session_state.portfolio_value:,.2f}",
            delta=None
        )

    with col2:
        # Get active currencies directly from detailed_allocation
        # This ensures it's always in sync with what's displayed in the dashboard
        currency_data = st.session_state.detailed_allocation
        active_currencies = []
        
        for _, row in currency_data.iterrows():
            alloc_str = row["Allocation (%)"]
            # Extract numeric value from percentage string
            alloc_value = float(alloc_str.strip('%'))
            if alloc_value > 0:
                active_currencies.append(row["Currency"])
        
        # Get count of active currencies and list them
        currency_count = len(active_currencies)
        currencies_list = ", ".join(active_currencies)
        
        # Display only the count in the metric
        st.metric(
            "Currencies Chosen",
            f"{currency_count}",
            delta=None
        )
        
        # Display currency names below the metric
        st.caption(f"{currencies_list}")

    with col3:
        # Expected Annual Return (based on risk profile)
        expected_returns = {
            "Conservative": 0.05,  # 5% expected return
            "Moderate": 0.08,      # 8% expected return
            "Aggressive": 0.12     # 12% expected return
        }
        annual_return_rate = expected_returns.get(risk_profile, 0.08)
        expected_return = st.session_state.portfolio_value * annual_return_rate
        
        st.metric(
            "Expected Annual Return",
            f"${expected_return:,.2f}",
            f"{annual_return_rate:.1%}",
            delta_color="normal"
        )

    # Middle Section: Portfolio Allocation from recommendations page
    st.subheader("Portfolio Allocation")
    
    col1, col2 = st.columns([3, 2])

    with col1:
        # Portfolio Pie Chart - Using data directly from detailed_allocation in session state
        # Extract currency and allocation data from detailed_allocation
        currency_data = st.session_state.detailed_allocation

        # Extract currencies and convert allocation percentages to numbers for the pie chart
        labels = currency_data["Currency"].tolist()
        
        # Extract allocation percentages and convert from string to numeric values
        values = []
        for alloc_str in currency_data["Allocation (%)"].tolist():
            # Remove % sign and convert to float
            alloc_value = float(alloc_str.strip('%'))
            values.append(alloc_value)
        
        # Filter out zero allocations for the pie chart
        filtered_labels = []
        filtered_values = []
        for label, value in zip(labels, values):
            if value > 0:
                filtered_labels.append(label)
                filtered_values.append(value)
        
        fig = go.Figure(data=[go.Pie(
            labels=filtered_labels,
            values=filtered_values,
            hole=0.5,
            textinfo='label+percent',
            marker_colors=['#1f77b4', '#ff7f0e', '#2ca02c', '#d62728', '#9467bd', '#8c564b', '#e377c2'],
            hoverinfo='label+value+percent',
            hovertemplate='%{label}: %{percent}<extra></extra>'
        )])

        fig.update_layout(
            title="Currency Allocation",
            legend=dict(orientation="h", yanchor="bottom", y=-0.1, xanchor="center", x=0.5),
            margin=dict(t=30, b=10, l=10, r=10),
            height=400
        )

        st.plotly_chart(fig, use_container_width=True)

    with col2:
        # Show detailed allocation table
        st.dataframe(st.session_state.detailed_allocation, hide_index=True, use_container_width=True)

    # Bottom Section: Historical Performance
    st.subheader("Historical Performance Simulation")
    
    # Convert view period to days for simulation
    days = view_period_to_days(time_period)
    end_date = datetime.now()
    start_date = end_date - timedelta(days=days)
    
    # Generate dates for x-axis
    date_range = pd.date_range(start=start_date, end=end_date, freq='D')
    
    # Simulate historical performance data
    # Different random seed for each currency to make them move somewhat independently
    np.random.seed(42)  # USD seed
    usd_volatility = 0.005  # Low volatility for USD
    usd_daily_changes = np.random.normal(0.0002, usd_volatility, len(date_range))
    usd_values = 100 * np.cumprod(1 + usd_daily_changes)
    
    np.random.seed(43)  # EUR seed
    eur_volatility = 0.008  # Medium volatility for EUR
    eur_daily_changes = np.random.normal(0.0003, eur_volatility, len(date_range))
    eur_values = 100 * np.cumprod(1 + eur_daily_changes)
    
    np.random.seed(44)  # GBP seed
    gbp_volatility = 0.01  # Higher volatility for GBP
    gbp_daily_changes = np.random.normal(0.0004, gbp_volatility, len(date_range))
    gbp_values = 100 * np.cumprod(1 + gbp_daily_changes)
    
    np.random.seed(45)  # ZAR seed
    zar_volatility = 0.015  # Highest volatility for ZAR
    zar_daily_changes = np.random.normal(0.0005, zar_volatility, len(date_range))
    zar_values = 100 * np.cumprod(1 + zar_daily_changes)
    
    # Get allocation percentages from detailed_allocation
    currency_allocations = {}
    for _, row in currency_data.iterrows():
        currency = row["Currency"]
        alloc_str = row["Allocation (%)"]
        alloc_value = float(alloc_str.strip('%')) / 100  # Convert percentage to decimal
        currency_allocations[currency] = alloc_value
    
    # Calculate portfolio value based on allocations from detailed_allocation
    portfolio_values = (
        usd_values * currency_allocations.get('USD', 0) +
        eur_values * currency_allocations.get('EUR', 0) +
        gbp_values * currency_allocations.get('GBP', 0) +
        zar_values * currency_allocations.get('ZAR', 0)
    )
    
    # Normalize to start at initial investment value
    initial_portfolio_index = portfolio_values[0]
    portfolio_values = portfolio_values * (st.session_state.portfolio_value / initial_portfolio_index)
    
    # Create the line chart
    fig = go.Figure()
    
    # Add lines for each currency (scaled to show relative performance)
    currency_colors = {
        'USD': '#1f77b4',
        'EUR': '#ff7f0e',
        'GBP': '#2ca02c',
        'ZAR': '#d62728'
    }
    
    # Add individual currency lines if they have non-zero allocation
    for currency, values, color_key in [
        ('USD', usd_values, 'USD'),
        ('EUR', eur_values, 'EUR'),
        ('GBP', gbp_values, 'GBP'),
        ('ZAR', zar_values, 'ZAR')
    ]:
        allocation = currency_allocations.get(currency, 0)
        if allocation > 0:
            # Scale to show relative performance but keep proportions
            scaled_values = values * (st.session_state.portfolio_value * allocation / values[0])
            
            fig.add_trace(go.Scatter(
                x=date_range,
                y=scaled_values,
                mode='lines',
                name=f"{currency} (scaled)",
                line=dict(color=currency_colors.get(currency, '#000000'), width=1, dash='dot'),
                opacity=0.7
            ))
    
    # Add portfolio value line (thicker, solid line)
    fig.add_trace(go.Scatter(
        x=date_range,
        y=portfolio_values,
        mode='lines',
        name='Portfolio Total',
        line=dict(color='#9467bd', width=3)
    ))
    
    # Add initial investment line
    fig.add_trace(go.Scatter(
        x=date_range,
        y=[st.session_state.portfolio_value] * len(date_range),
        mode='lines',
        name='Initial Investment',
        line=dict(color='#000000', width=1, dash='dash'),
        opacity=0.5
    ))
    
    # Update layout
    fig.update_layout(
        title=f"Historical Performance ({time_period})",
        xaxis_title="Date",
        yaxis_title="Value (USD)",
        legend=dict(orientation="h", yanchor="bottom", y=-0.2, xanchor="center", x=0.5),
        margin=dict(t=50, b=50, l=30, r=30),
        height=500,
        hovermode="x unified"
    )
    
    # Format the y-axis as currency
    fig.update_yaxes(tickprefix="$", tickformat=",.2f")
    
    st.plotly_chart(fig, use_container_width=True)
    
    # Add disclaimer about simulated data
    st.caption("Note: This is a simulated historical performance based on typical currency volatility patterns. Past performance is not indicative of future results.")
    
    # Add buttons at the bottom of the page
    st.subheader("Portfolio Actions")
    
    # Create a container for the three action buttons in one row
    col1, col2, col3 = st.columns(3)
    with col1:
        st.button("Proceed with Investment", on_click=proceed_with_investment, type="primary")
    with col2:
        st.button("Hold Investment", on_click=hold_investment, type="secondary")
    with col3:
        st.button("Adjust Portfolio Recommendations", 
                on_click=lambda: setattr(st.session_state, 'current_page', 'recommendations'),
                type="secondary")
    
    # Display current status if it exists
    if "portfolio_status" in st.session_state and st.session_state.portfolio_status:
        status_color = "green" if st.session_state.portfolio_status == "Proceeded" else "orange"
        st.markdown(f"<div style='padding: 10px; border-radius: 5px; background-color: {status_color}; color: white; margin-top:10px;'><strong>Current Status:</strong> {st.session_state.portfolio_status}</div>", unsafe_allow_html=True)
    
    # Add some spacing
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Add the back button BELOW the action buttons in its own row
    st.button("Back to Recommendations Page", 
              on_click=go_to_recommendations,
              type="primary")

# Run the app
if __name__ == "__main__":
    main()