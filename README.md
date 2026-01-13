# 🌍 Optimal Currency Allocation Model

*A Machine Learning–Driven Investment Portfolio Optimization System*

A **Streamlit-based web application** that implements and evaluates a machine learning framework for allocating currencies in investment portfolios. The system aims to **maximize risk-adjusted returns** by dynamically adapting to changing market conditions and extracting sophisticated patterns from historical exchange rate behaviour.

---

## 🎯 Project Objective

To design, implement, and evaluate a machine learning–driven framework that:

* Allocates currencies optimally in an investment portfolio
* Maximizes **risk-adjusted returns**
* Dynamically responds to changing market conditions
* Extracts advanced patterns from historical exchange rate data

The system supports investor decision-making through intelligent recommendations, portfolio analytics, and interactive visualisation.

---

## ✨ Key Features

### 🔐 Risk Profile Assessment

An interactive questionnaire that determines the investor’s risk appetite:

* Conservative
* Moderate
* Aggressive

The system evaluates:

* Risk tolerance
* Investment horizon
* Market volatility sensitivity
* Financial goals

A dynamic scoring algorithm maps user responses to a personalized risk profile.

---

### 💡 Smart Currency Allocation Engine

Personalized portfolio recommendations based on:

* Historical performance analysis
* Risk-adjusted return metrics (Sharpe Ratio)
* Volatility (Standard Deviation)
* Maximum Drawdown
* Investment time horizon

The model dynamically adjusts currency weightings to align with the investor’s risk profile.

---

### 📊 Portfolio Analytics Dashboard

An interactive dashboard providing:

* Real-time portfolio allocation (pie chart)
* Historical performance simulation
* Expected return calculations
* Portfolio performance metrics
* Multi-currency investment support

---

### 🔁 Dynamic Market Analysis

* Analyses up to **10 years** of historical exchange rate data
* Automatically recalculates metrics as market conditions evolve

---

### 🌐 Multi-Currency Support

Supports the following currencies:

* USD – US Dollar
* EUR – Euro
* GBP – British Pound
* JPY – Japanese Yen
* NZD – New Zealand Dollar
* ZiG – Zimbabwe Gold Currency

---

## 🛠️ Technologies Used

| Technology       | Purpose                        |
| ---------------- | ------------------------------ |
| **Python 3.10+** | Core programming language      |
| **Streamlit**    | Web application framework      |
| **Pandas**       | Data manipulation and analysis |
| **NumPy**        | Numerical computations         |
| **Plotly**       | Interactive data visualisation |
| **Scikit-learn** | Machine learning algorithms    |

---

## 📋 Prerequisites

Ensure the following are installed on your system:

* Python 3.10 or later
* pip (Python package installer)
* Git

---

## 🚀 Installation Guide

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/GamuNyatsanza/Optimal-Currency-Allocation-Model.git
cd Optimal-Currency-Allocation-Model
```

### 2️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 3️⃣ Prepare Dataset

Ensure historical currency CSV files are stored in the `data/` directory using the format:

```
USD_GBP Historical Data.csv  
EUR_USD Historical Data.csv  
JPY_USD Historical Data.csv  
```

Each file should contain:

* `Date` column
* `Price` column (exchange rate)

---

## 💻 Running the Application

Launch the Streamlit app locally:

```bash
streamlit run streamlit_app.py
```

The application will open in your browser at:

```
http://localhost:8501
```

---

### 🔑 Default Login Credentials

| Username | Password |
| -------- | -------- |
| admin    | admin    |

*(For demonstration purposes only.)*

---

## 📁 Project Structure

```
Optimal-Currency-Allocation-Model/
│
├── streamlit_app.py        # Main application entry point
├── login.py               # Authentication module
├── recommendations.py     # Currency allocation engine
├── dashboard.py           # Portfolio visualisation dashboard
├── data/                 # Historical exchange rate datasets
│   ├── USD_GBP Historical Data.csv
│   ├── EUR_USD Historical Data.csv
│   └── ...
├── requirements.txt      # Project dependencies
├── .gitignore            # Git ignore file
└── README.md             # Project documentation
```

---

## 📈 System Capabilities

### 🔍 Risk Analysis Engine

* Interactive investor profiling
* Dynamic risk scoring
* Investment horizon modelling

---

### 📊 Financial Metrics Computation

For each currency:

* Annual Returns
* Volatility (Standard Deviation)
* Maximum Drawdown
* Sharpe Ratio

---

### 📉 Portfolio Simulation

* Backtesting over historical data
* Performance trend visualisation
* Portfolio optimisation based on risk profile

---

## 🌐 Deployment

The application can be deployed on **Streamlit Cloud**:

1. Push your repository to GitHub
2. Visit [https://share.streamlit.io](https://share.streamlit.io)
3. Connect your GitHub account
4. Select `streamlit_app.py` as the entry file
5. Deploy

---

### 🔗 Live Demo

👉 **[https://optimal-currency-allocation-model.streamlit.app](https://optimal-currency-allocation-model.streamlit.app)**

---

## 🔒 Security Disclaimer

This application uses a basic authentication system for demonstration and academic purposes only.
For production environments, implement:

* Secure password hashing
* User session management
* Encrypted authentication
* Role-based access control

---

## 🤝 Contributing

Contributions are welcome!

1. Fork the repository
2. Create a new feature branch
3. Commit your changes
4. Open a Pull Request

---

## 📝 License

This project is licensed under the **MIT License**.
See the `LICENSE` file for full details.

---

## 📧 Contact

**Gamuchirai Whitney Nyatsanza**
📩 Email: [whitneynyatsanza@gmail.com](mailto:whitneynyatsanza@gmail.com)
🔗 GitHub: [https://github.com/GamuNyatsanza](https://github.com/GamuNyatsanza)

---

## 🙏 Acknowledgements

* Historical currency data providers
* Streamlit community
* Open-source contributors
* Academic research in quantitative finance

---

## ⚠️ Disclaimer

> Past performance is not indicative of future results.
> This application is for educational and research purposes only and should not be considered financial advice.

---

