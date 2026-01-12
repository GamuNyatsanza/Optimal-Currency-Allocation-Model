A Streamlit-based web application that creates and assesses a machine learning framework which allocates currencies in investment portfolios to maximize risk-adjusted returns by dynamically responding to varying market conditions and extracting sophisticated patterns in exchange rate behaviour.
🎯 Project Objective
To create and assess a machine learning framework which allocates currencies in investment portfolios to maximize risk-adjusted returns by dynamically responding to varying market conditions and extracting sophisticated patterns in exchange rate behaviour.
✨ Features

Risk Assessment: Comprehensive questionnaire to determine your investment risk profile (Conservative, Moderate, Aggressive)
Smart Recommendations: Personalized currency allocation suggestions based on:

Historical performance analysis
Risk-adjusted returns (Sharpe ratio)
Volatility and maximum drawdown metrics
Investment time horizon


Portfolio Dashboard: Interactive visualization of your portfolio with:

Real-time allocation pie charts
Historical performance simulation
Expected returns calculation
Multi-currency support


Dynamic Analysis: Analyzes up to 10 years of historical exchange rate data
Multi-Currency Support: USD, EUR, GBP, JPY, NZD, ZiGl

🛠️ Technologies Used

Python 3.10+
Streamlit - Web application framework
Pandas - Data manipulation and analysis
NumPy - Numerical computations
Plotly - Interactive data visualizations

📋 Prerequisites

Python 3.10 or higher
pip (Python package installer)
Git

🚀 Installation
1. Clone the repository
bashgit clone https://github.com/GamuNyatsanza/Optimal-Currency-Allocation-Model.git
cd currency-portfolio-app
2. Install dependencies
bashpip install -r requirements.txt
3. Prepare your data
Ensure your historical currency data CSV files are in the data/ directory with the naming convention:

USD_GBP Historical Data.csv
EUR_USD Historical Data.csv
etc.

💻 Usage
Run locally
bashstreamlit run streamlit_app.py
The app will open in your default browser at http://localhost:8501
Default Login Credentials

Username: admin
Password: admin

📁 Project Structure
currency-portfolio-app/
├── streamlit_app.py       # Main entry point
├── login.py               # Authentication page
├── recommendations.py     # Currency recommendations engine
├── dashboard.py          # Portfolio visualization dashboard
├── data/                 # Historical currency data (CSV files)
│   ├── USD_GBP Historical Data.csv
│   ├── EUR_USD Historical Data.csv
│   └── ...
├── requirements.txt      # Python dependencies
├── .gitignore           # Git ignore file
└── README.md            # This file
🎨 Features Breakdown
Risk Profile Assessment

Interactive questionnaire covering:

Risk tolerance percentage
Investment horizon
Reaction to market volatility
Financial goals


Dynamic risk scoring algorithm

Currency Recommendations

Historical performance analysis over multiple timeframes
Calculation of key metrics:

Annual returns
Volatility (standard deviation)
Maximum drawdown
Sharpe ratio


Personalized allocation based on risk profile

Portfolio Dashboard

Visual portfolio allocation (pie chart)
Simulated historical performance charts
Real-time performance metrics
Portfolio action buttons (Proceed/Hold/Adjust)

📊 Data Sources
The application uses historical currency exchange rate data stored in CSV format. Each CSV file should contain:

Date column
Price column (exchange rate)

🌐 Deployment
This app can be deployed on Streamlit Cloud:

Push your code to GitHub
Go to share.streamlit.io
Connect your GitHub repository
Select streamlit_app.py as the main file
Deploy!

Live Demo: [optimal-currency-allocation-model.streamlit.app]
🔒 Security Note
This application uses a simple authentication system for demonstration purposes. For production use, implement proper authentication with secure password hashing and user management.
🤝 Contributing
Contributions are welcome! Please feel free to submit a Pull Request.
📝 License
This project is licensed under the MIT License - see the LICENSE file for details.
📧 Contact
Your Name - [whitneynyatsanza@gmail.com]
Project Link: https://github.com/GamuNyatsanza/OptimalCurrencyAllocation
🙏 Acknowledgments

Historical currency data providers
Streamlit community
Open-source contributors


Note: Past performance is not indicative of future results. This tool is for educational purposes and should not be considered as financial advice.