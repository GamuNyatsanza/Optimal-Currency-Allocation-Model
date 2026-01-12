import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
from datetime import datetime, timedelta
import os

# Page configuration
st.set_page_config(
    page_title="Currency Recommendations",
    layout="wide",
)

# Available currencies
AVAILABLE_CURRENCIES = ['USD', 'EUR', 'GBP', 'JPY', 'NZD', 'ZiGl']

# Path to the datasets
DATASET_PATH = os.path.join(os.path.dirname(__file__), 'data')

# Initialize session state with default values if they don't exist
if 'portfolio_value' not in st.session_state:
    st.session_state.portfolio_value = 10000  # Default value
if 'portfolio_allocation' not in st.session_state:
    st.session_state.portfolio_allocation = {
        'USD': 0.4,  # 40% USD
        'EUR': 0.3,  # 30% EUR
        'GBP': 0.2,  # 20% GBP
        'NZD': 0.1   # 10% ZAR
    }
if 'investment_decision' not in st.session_state:
    st.session_state.investment_decision = None  # Default value
if 'current_page' not in st.session_state:
    st.session_state.current_page = "recommendations"
if 'detailed_allocation' not in st.session_state:
    # Initialize detailed allocation based on default portfolio allocation
    detailed_data = []
    for currency, allocation in st.session_state.portfolio_allocation.items():
        amount = st.session_state.portfolio_value * allocation
        detailed_data.append({
            "Currency": currency,
            "Amount": f"${amount:,.2f}",
            "Allocation (%)": f"{allocation * 100:.1f}%"
        })
    st.session_state.detailed_allocation = pd.DataFrame(detailed_data)
if 'base_currency' not in st.session_state:
    st.session_state.base_currency = 'USD'  # Default base currency

# Function to determine risk tolerance
def determine_risk_tolerance():
    """Ask questions to determine the investor's risk tolerance."""
    st.subheader("1. Set Your Risk Profile")

    # Question 1: Percentage of money willing to risk/lose
    risk_percentage = st.slider(
        "What percentage of your investment are you willing to risk/lose?",
        min_value=0,
        max_value=100,
        value=10,
        step=5,
        help="The percentage represents how much risk you're comfortable taking. A higher percentage means you're willing to take on more risk for potentially higher returns. A lower percentage means you prefer safer, more stable investments."
    )

    # Question 2: Investment horizon
    investment_horizon = st.selectbox(
        "What is your investment horizon?",
        ["Less than 1 year", "1-3 years", "3-5 years", "More than 5 years"],
        help="The more time you have to invest, the more risk you can afford to take. This is because short-term ups and downs even out over the long run, giving you a better chance to recover from any losses and benefit from growth"
    )

    # Question 3: Reaction to market volatility
    reaction_to_volatility = st.selectbox(
        "How do you react to market volatility?",
        ["I panic and sell my investments", "I feel uneasy but hold my investments", "I see it as an opportunity to buy more"],
        help="If market ups and downs make you nervous and you prefer stability, you likely have a low risk tolerance. If you're comfortable riding out fluctuations for the chance of higher returns, your risk tolerance is higher."
    )

    # Question 4: Financial goals
    financial_goals = st.selectbox(
        "What are your primary financial goals?",
        ["Preserve capital", "Generate steady income", "Maximize long-term growth"],
        help="If your goal is to grow your investment significantly, you may need to take on more risk. Higher-risk investments, like stocks or emerging market currencies, have the potential for greater returns over time. However, they also come with bigger ups and downs. On the other hand, if your goal is to preserve your money and avoid large losses, a lower-risk approach may be better. Safer investments, like bonds or stable currencies, offer more stability but usually grow at a slower rate."
    )

    # Calculate risk tolerance score
    risk_score = 0

    # Risk percentage scoring
    if risk_percentage <= 10:
        risk_score += 1
    elif 10 < risk_percentage <= 30:
        risk_score += 2
    else:
        risk_score += 3

    # Investment horizon scoring
    if investment_horizon == "Less than 1 year":
        risk_score += 1
    elif investment_horizon == "1-3 years":
        risk_score += 2
    else:
        risk_score += 3

    # Reaction to volatility scoring
    if reaction_to_volatility == "I panic and sell my investments":
        risk_score += 1
    elif reaction_to_volatility == "I feel uneasy but hold my investments":
        risk_score += 2
    else:
        risk_score += 3

    # Financial goals scoring
    if financial_goals == "Preserve capital":
        risk_score += 1
    elif financial_goals == "Generate steady income":
        risk_score += 2
    else:
        risk_score += 3

    # Determine risk tolerance level
    if risk_score <= 5:
        return "Conservative"
    elif 5 < risk_score <= 8:
        return "Moderate"
    else:
        return "Aggressive"

# Function to load currency data from CSV
def load_currency_data(currency_pair):
    """Load historical data for a currency pair from a CSV file."""
    file_name = f"{currency_pair} Historical Data.csv"
    file_path = os.path.join(DATASET_PATH, file_name)
    
    try:
        data = pd.read_csv(file_path)
        # Ensure the 'Date' column is in datetime format
        data['Date'] = pd.to_datetime(data['Date'])
        # Sort by date in ascending order
        data = data.sort_values(by='Date', ascending=True)
        return data
    except Exception as e:
        st.error(f"Error loading data for {currency_pair}: {e}")
        return None

# Helper function to get current exchange rates
def get_latest_exchange_rates(currencies, base_currency='USD'):
    """Get the latest exchange rates from USD to all other currencies."""
    exchange_rates = {'USD': 1.0}  # USD to USD is always 1.0
    
    for currency in currencies:
        if currency == 'USD':
            continue  # Skip USD as it's already set
            
        # For USD-based rates we already have
        if base_currency == 'USD':
            # Try to load appropriate data file based on currency
            try:
                if currency == 'GBP' or currency == 'ZiGl':
                    # For these currencies, we have USD_XXX format
                    data = load_currency_data(f"USD_{currency}")
                    if data is not None and not data.empty:
                        # Get the most recent rate
                        latest_rate = data.iloc[-1]['Price']
                        exchange_rates[currency] = float(latest_rate)
                else:
                    # For other currencies like EUR, we have XXX_USD format
                    data = load_currency_data(f"{currency}_USD")
                    if data is not None and not data.empty:
                        # Get the most recent rate and invert it (since XXX_USD is the inverse of USD_XXX)
                        latest_rate = 1.0 / data.iloc[-1]['Price']
                        exchange_rates[currency] = float(latest_rate)
            except Exception as e:
                st.warning(f"Could not get latest exchange rate for {currency}: {e}")
                exchange_rates[currency] = 1.0  # Default fallback
    
    # If base currency is not USD, we need to convert all rates
    if base_currency != 'USD' and base_currency in exchange_rates:
        base_rate = exchange_rates[base_currency]
        # Convert all rates relative to the new base currency
        exchange_rates = {curr: rate / base_rate for curr, rate in exchange_rates.items()}
    
    return exchange_rates

# Function to analyze currency performance
def analyze_currency_performance(currencies, start_date, end_date, base_currency='USD', include_base=False):
    """Analyze currency performance and return risk-adjusted metrics."""
    performance_data = {}
    
    # Always work with USD internally, and convert at the end if needed
    internal_base = 'USD'
    
    # If include_base is True, add a dummy entry for the base currency
    if include_base:
        performance_data[base_currency] = {
            'annual_return': 0.0,  # Base currency doesn't change relative to itself
            'volatility': 0.0,
            'max_drawdown': 0.0,
            'sharpe_ratio': 0.0,
            'risk_score': 5.0  # Neutral risk score for base currency
        }
    
    for currency in currencies:
        if currency == base_currency:
            continue
            
        # Always use USD as internal base for calculations
        if internal_base == 'USD':
            if currency == 'GBP' or currency == 'ZiGl':
                currency_pair = f"USD_{currency}"  # USD_GBP, USD_ZiGl
            else:
                currency_pair = f"{currency}_USD"  # EUR_USD, NZD_USD, etc.
        else:
            currency_pair = f"{currency}_{internal_base}"  # Format: GBP_USD, EUR_USD, etc.
        
        # Load historical data
        data = load_currency_data(currency_pair)
        if data is None:
            continue
        
        try:
            # Filter data for the specified date range
            data = data[(data['Date'] >= start_date) & (data['Date'] <= end_date)]
            
            if not data.empty:
                # Calculate daily returns
                if internal_base == 'USD':
                    # If internal base is USD, handle the format appropriately
                    if currency == 'GBP' or currency == 'ZiGl':
                        # For USD_XXX, use price directly
                        data['Daily Return'] = data['Price'].pct_change().dropna()
                    else:
                        # For XXX_USD, invert the price change
                        # The return should be negative of the price change (since price increase means USD depreciates)
                        data['Daily Return'] = -data['Price'].pct_change().dropna()
                else:
                    # If internal base is not USD, convert the price back to USD
                    if currency == 'GBP':
                        # For GBP, the dataset is USD_GBP, so we need to invert the price
                        data['Price'] = 1 / data['Price']
                    data['Daily Return'] = data['Price'].pct_change().dropna()
                
                if len(data['Daily Return']) > 0:
                    # Calculate metrics
                    annual_return = float(data['Daily Return'].mean() * 252)
                    volatility = float(data['Daily Return'].std() * np.sqrt(252))
                    
                    # Calculate maximum drawdown
                    cumulative_returns = (1 + data['Daily Return']).cumprod()
                    rolling_max = cumulative_returns.expanding().max()
                    drawdowns = (cumulative_returns - rolling_max) / rolling_max
                    max_drawdown = float(drawdowns.min())
                    
                    # Calculate Sharpe ratio (assuming 0% risk-free rate for simplicity)
                    sharpe_ratio = float(annual_return / volatility if volatility != 0 else 0)
                    
                    # Store metrics
                    performance_data[currency] = {
                        'annual_return': annual_return,
                        'volatility': volatility,
                        'max_drawdown': max_drawdown,
                        'sharpe_ratio': sharpe_ratio,
                        'risk_score': calculate_risk_score(annual_return, volatility, max_drawdown)
                    }
                    
        except Exception as e:
            st.error(f"Error analyzing {currency}: {str(e)}")
            continue
    
    return performance_data

# Function to calculate risk score
def calculate_risk_score(return_rate, volatility, max_drawdown):
    """Calculate a risk score from 1-10 based on performance metrics."""
    try:
        return_score = min(max((return_rate + 0.1) * 5, 0), 10)
        volatility_score = min(max((0.2 - volatility) * 20, 0), 10)
        drawdown_score = min(max((0 - max_drawdown) * 10, 0), 10)
        
        return float((return_score + volatility_score + drawdown_score) / 3)
    except:
        return 5.0  # Return middle score if calculation fails

# Function to generate personalized recommendations
def get_personalized_recommendations(performance_data, risk_tolerance, total_value, investment_period, base_currency):
    """Generate personalized currency recommendations based on risk profile and investment period."""
    if not performance_data:
        return {}, []
    
    # Define risk profile weights
    risk_weights = {
        "Conservative": {'volatility': 0.5, 'sharpe': 0.3, 'return': 0.2},
        "Moderate": {'volatility': 0.3, 'sharpe': 0.4, 'return': 0.3},
        "Aggressive": {'volatility': 0.2, 'sharpe': 0.3, 'return': 0.5}
    }
    
    # Adjust weights based on investment period
    period_adjustments = {
        "1 month": {'volatility': 0.15, 'sharpe': 0.15, 'return': -0.3},
        "3 months": {'volatility': 0.12, 'sharpe': 0.12, 'return': -0.24},
        "6 months": {'volatility': 0.1, 'sharpe': 0.1, 'return': -0.2},
        "1 year": {'volatility': 0, 'sharpe': 0, 'return': 0},
        "2 years": {'volatility': -0.05, 'sharpe': -0.05, 'return': 0.1},
        "3 years": {'volatility': -0.08, 'sharpe': -0.08, 'return': 0.16},
        "5 years": {'volatility': -0.1, 'sharpe': -0.1, 'return': 0.2},
        "10 years": {'volatility': -0.12, 'sharpe': -0.12, 'return': 0.24}
    }
    
    # Get base weights from risk profile
    weights = risk_weights[risk_tolerance].copy()
    
    # Apply adjustments for investment period
    period_adjust = period_adjustments.get(investment_period, {'volatility': 0, 'sharpe': 0, 'return': 0})
    for key in weights:
        weights[key] = max(0.1, min(0.7, weights[key] + period_adjust.get(key, 0)))
    
    # Normalize weights to sum to 1
    total_weight = sum(weights.values())
    weights = {k: v/total_weight for k, v in weights.items()}
    
    scores = {}
    
    for currency, metrics in performance_data.items():
        try:
            # Normalize metrics for scoring
            vol_score = 1 / metrics['volatility'] if metrics['volatility'] != 0 else 10  # Higher score for lower volatility
            sharpe_score = metrics['sharpe_ratio']
            return_score = metrics['annual_return']
            
            # Calculate weighted score
            score = (weights['volatility'] * vol_score +
                    weights['sharpe'] * sharpe_score +
                    weights['return'] * return_score)
            
            scores[currency] = max(float(score), 0)
        except:
            continue
    
    # Calculate allocations
    total_score = sum(scores.values())
    if total_score > 0:
        allocations = {currency: (score / total_score) * total_value 
                      for currency, score in scores.items()}
    else:
        allocations = {currency: total_value / len(scores) 
                      for currency in scores}
    
    # Generate insights
    insights = generate_investment_insights(performance_data, risk_tolerance, investment_period, base_currency)
    
    return allocations, insights

# Function to generate investment insights
def generate_investment_insights(performance_data, risk_tolerance, investment_period, base_currency):
    """Generate personalized investment insights based on performance data, risk profile, and investment period."""
    insights = []
    
    if not performance_data:
        return ["Insufficient data to generate detailed insights"]
    
    try:
        # Sort currencies by different metrics
        currencies_by_return = sorted(
            [(k, v['annual_return']) for k, v in performance_data.items()],
            key=lambda x: x[1],
            reverse=True
        )
        
        currencies_by_stability = sorted(
            [(k, v['volatility']) for k, v in performance_data.items()],
            key=lambda x: x[1]
        )
        
        currencies_by_sharpe = sorted(
            [(k, v['sharpe_ratio']) for k, v in performance_data.items()],
            key=lambda x: x[1],
            reverse=True
        )
        
        # Add period-specific insights
        period_prefix = f"For {investment_period} investment: "
        
        if risk_tolerance == "Conservative":
            if currencies_by_stability:
                stable_curr = currencies_by_stability[0]
                insights.append(f"🔒 Most stable currency: {stable_curr[0]} (volatility: {stable_curr[1]:.1%})")
                best_stable_return = next((x for x in currencies_by_return if x[0] == stable_curr[0]), None)
                if best_stable_return and best_stable_return[1] > 0:
                    insights.append(f"{period_prefix}💫 Consider {stable_curr[0]} for stable returns")
                
        elif risk_tolerance == "Moderate":
            if currencies_by_sharpe:
                best_sharpe = currencies_by_sharpe[0]
                insights.append(f"⚖️ Best risk-adjusted return: {best_sharpe[0]} (Sharpe ratio: {best_sharpe[1]:.2f})")
                if currencies_by_stability:
                    insights.append(f"{period_prefix}📊 Balance opportunity with {best_sharpe[0]} and {currencies_by_stability[0][0]}")
                
        else:  # Aggressive
            if currencies_by_return:
                best_return = currencies_by_return[0]
                insights.append(f"🚀 Highest return potential: {best_return[0]} ({best_return[1]:.1%} annual return)")
                if len(currencies_by_return) > 1:
                    insights.append(f"{period_prefix}💎 Growth opportunity in {best_return[0]} and {currencies_by_return[1][0]}")
        
        # Add best return currency based on period
        if currencies_by_return:
            insights.append(f"📈 {period_prefix}Best performing currency: {currencies_by_return[0][0]} ({currencies_by_return[0][1]:.1%})")
            
        # Add base currency specific insight
        if base_currency != 'USD':
            insights.append(f"💱 All calculations are relative to your base currency ({base_currency})")
        
    except Exception as e:
        insights.append("Unable to generate detailed insights due to data limitations")
    
    return insights

# Function to convert currency amounts
def convert_currency_amounts(allocations, from_currency, to_currency):
    """Convert currency amounts from one base currency to another."""
    if from_currency == to_currency:
        return allocations
    
    # Get exchange rates
    exchange_rates = get_latest_exchange_rates(list(allocations.keys()) + [from_currency, to_currency])
    
    if from_currency == 'USD':
        # Direct conversion from USD to target currency
        rate = exchange_rates.get(to_currency, 1.0)
        converted = {k: v * rate for k, v in allocations.items()}
    elif to_currency == 'USD':
        # Direct conversion from source to USD
        rate = 1.0 / exchange_rates.get(from_currency, 1.0)
        converted = {k: v * rate for k, v in allocations.items()}
    else:
        # Convert through USD
        rate_from = exchange_rates.get(from_currency, 1.0)
        rate_to = exchange_rates.get(to_currency, 1.0)
        cross_rate = rate_to / rate_from
        converted = {k: v * cross_rate for k, v in allocations.items()}
    
    return converted

# Main function
def main():
    # Check if we should be on this page
    if st.session_state.current_page != "recommendations":
        if st.session_state.current_page == "dashboard":
            # Import and run dashboard
            import dashboard
            dashboard.main()
            return
    
    st.title("Currency Recommendations")

    # Determine risk tolerance
    risk_tolerance = determine_risk_tolerance()
    st.success(f"Your risk tolerance is: **{risk_tolerance}**")

    # Investment details
    st.subheader("2. Select Your Investment Details")
    
    # Allow user to select base currency
    base_currency = st.selectbox(
        "Select Your Base Currency",
        AVAILABLE_CURRENCIES,
        index=AVAILABLE_CURRENCIES.index(st.session_state.base_currency) if st.session_state.base_currency in AVAILABLE_CURRENCIES else 0
    )
    
    # Update session state with the selected base currency
    st.session_state.base_currency = base_currency
    
    # Display info about base currency
    st.info(f"Base Currency: {base_currency}")
    
    # Add a note about available currencies
    if base_currency != 'USD':
        st.info("Note: Exchange rates will be calculated relative to your base currency.")

    investment_period = st.selectbox(
        "Select Your Investment Period",
        ["1 month", "3 months", "6 months", "1 year", "2 years", "3 years", "5 years", "10 years"]
    )

    # Make sure portfolio_value is initialized in session state
    if 'portfolio_value' not in st.session_state:
        st.session_state.portfolio_value = 10000.0
    
    # Use existing portfolio value if available
    default_investment_amount = st.session_state.portfolio_value
    
    investment_amount = st.number_input(
        f"Total Investment Amount ({base_currency})",
        min_value=100.0,
        value=float(default_investment_amount),
        step=100.0
    )
    
    # Fixed: Safely update portfolio value in session state
    if 'portfolio_value' not in st.session_state:
        st.session_state.portfolio_value = investment_amount
    elif investment_amount != st.session_state.portfolio_value:
        st.session_state.portfolio_value = investment_amount

    include_base_currency = st.checkbox(f"Include {base_currency} in portfolio allocation", value=True)

    available_target_currencies = [c for c in AVAILABLE_CURRENCIES if c != base_currency]
    
    # Pre-select currencies that are in the current portfolio if possible
    default_selections = []
    if 'portfolio_allocation' in st.session_state:
        for currency in st.session_state.portfolio_allocation:
            if currency in available_target_currencies:
                default_selections.append(currency)
    
    if not default_selections and available_target_currencies:
        default_selections = available_target_currencies[:2]
    
    target_currencies = st.multiselect(
        "Select Currencies to Consider for Investment",
        available_target_currencies,
        default=default_selections
    )

    if (target_currencies or include_base_currency) and investment_amount > 0:
        # Determine analysis period based on investment period
        if "month" in investment_period:
            if "1 month" == investment_period:
                lookback_days = 90  # 3 months of data for 1 month investment
            elif "3 months" == investment_period:
                lookback_days = 180  # 6 months of data for 3 months investment
            else:  # 6 months
                lookback_days = 365  # 1 year of data for 6 months investment
        else:
            # Extract the number from the investment period
            years = int(investment_period.split()[0])
            lookback_days = 365 * min(years * 2, 10)  # Cap at 10 years of data
        
        start_date = datetime.now() - timedelta(days=lookback_days)
        end_date = datetime.now()
        
        if st.button("Generate Recommendations"):
            with st.spinner(f"Analyzing {lookback_days//365} year(s) of market data to generate personalized recommendations..."):
                # Convert investment amount to USD for internal calculations
                usd_investment_amount = investment_amount
                if base_currency != 'USD':
                    # Get exchange rate to convert to USD
                    exchange_rates = get_latest_exchange_rates([base_currency])
                    usd_rate = 1.0 / exchange_rates.get(base_currency, 1.0)
                    usd_investment_amount = investment_amount * usd_rate
                
                # Analyze performance (always based on USD)
                performance_data = analyze_currency_performance(
                    target_currencies,
                    start_date, 
                    end_date, 
                    base_currency='USD',  # Always use USD internally
                    include_base=(include_base_currency and base_currency == 'USD')  # Only include base if it's USD
                )
                
                # For non-USD base currency, add it to the performance data if requested
                if base_currency != 'USD' and include_base_currency:
                    base_currency_data = analyze_currency_performance(
                        [base_currency],
                        start_date,
                        end_date,
                        base_currency='USD',
                        include_base=False
                    )
                    if base_currency in base_currency_data:
                        performance_data[base_currency] = base_currency_data[base_currency]
                    else:
                        # Add dummy entry for base currency if analysis failed
                        performance_data[base_currency] = {
                            'annual_return': 0.0,
                            'volatility': 0.0,
                            'max_drawdown': 0.0,
                            'sharpe_ratio': 0.0,
                            'risk_score': 5.0
                        }
                
                if performance_data:
                    # Generate recommendations (still in USD)
                    allocations, insights = get_personalized_recommendations(
                        performance_data, 
                        risk_tolerance, 
                        usd_investment_amount,
                        investment_period,
                        base_currency
                    )
                    
                    if allocations:
                        # Convert allocations back to the selected base currency
                        if base_currency != 'USD':
                            allocations = convert_currency_amounts(allocations, 'USD', base_currency)
                        
                        # Display recommendations
                        st.subheader("Your Personalized Portfolio Recommendation")
                        
                        # Portfolio allocation chart
                        fig = go.Figure(data=[go.Pie(
                            labels=list(allocations.keys()),
                            values=list(allocations.values()),
                            hole=0.5,
                            textinfo='label+percent'
                        )])
                        
                        fig.update_layout(
                            title=f"Recommended Portfolio Allocation ({base_currency})",
                            showlegend=True,
                            height=400
                        )
                        st.plotly_chart(fig, use_container_width=True)
                        
                        # Display insights
                        if insights:
                            st.subheader("Investment Insights")
                            for insight in insights:
                                st.info(insight)
                        
                        # Display allocation table
                        st.subheader("Detailed Allocation")
                        allocation_df = pd.DataFrame({
                            'Currency': allocations.keys(),
                            f'Amount ({base_currency})': [f"{value:,.2f}" for value in allocations.values()],
                            'Allocation (%)': [f"{(value/investment_amount)*100:.1f}%" for value in allocations.values()]
                        })
                        st.table(allocation_df)
                        
                        # Auto-update portfolio with new recommendation
                        # Calculate new allocation percentages
                        new_allocation = {currency: value/investment_amount 
                                        for currency, value in allocations.items()}
                        
                        # Update session state
                        st.session_state.portfolio_allocation = new_allocation
                        st.session_state.portfolio_value = investment_amount
                        st.session_state.investment_decision = f"{risk_tolerance} {investment_period} strategy"
                        
                        # Calculate expected return based on risk profile
                        expected_returns = {
                            "Conservative": 0.05,  # 5% expected return
                            "Moderate": 0.08,      # 8% expected return
                            "Aggressive": 0.12     # 12% expected return
                        }
                        annual_return_rate = expected_returns.get(risk_tolerance, 0.08)
                        st.session_state.expected_return = investment_amount * annual_return_rate
                        
                        # Update detailed allocation for dashboard
                        detailed_data = []
                        for currency, amount in allocations.items():
                            detailed_data.append({
                                "Currency": currency,
                                "Amount": f"{base_currency} {amount:,.2f}",
                                "Allocation (%)": f"{(amount/investment_amount)*100:.1f}%"
                            })
                        st.session_state.detailed_allocation = pd.DataFrame(detailed_data)
                        
                        st.success("Portfolio updated successfully! View details on the Dashboard.")
                
                else:
                    st.warning("Unable to generate recommendations due to insufficient market data.")
        else:
            st.info("Click 'Generate Recommendations' to see personalized currency allocations")
    else:
        st.warning("Please select at least one target currency or include your base currency, and enter an investment amount to receive recommendations.")

    st.markdown("---")
    st.caption(f"Recommendations are based on historical performance data, your risk profile, and investment period.")
    
    # Navigation button to Dashboard moved to bottom of page
    if st.button("Go to Dashboard"):
        st.session_state.current_page = "dashboard"
        st.rerun()

# Run the app
if __name__ == "__main__":
    main()