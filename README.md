# Market Basket Analysis Web Application

A powerful, end-to-end Data Science project built using **Django** and **Machine Learning** (Apriori Algorithm) to identify purchase patterns and customer buying behaviors from retail transaction datasets.

## 🚀 Overview
This application performs Market Basket Analysis on uploaded retail transaction data (CSV/Excel). It utilizes the **Apriori algorithm** to generate Association Rules, calculating key metrics like **Support, Confidence, and Lift**. It provides interactive visualizations and automated business recommendations to help retailers optimize store layouts and marketing strategies.

## 🛠 Tech Stack
*   **Backend:** Django (Python)
*   **Data Processing:** Pandas, NumPy
*   **Machine Learning:** mlxtend (Apriori Algorithm)
*   **Visualization:** Matplotlib, Seaborn
*   **Database:** SQLite (default for Django)

## 🔑 Key Features
*   **Dynamic Data Processing:** Supports both CSV and Excel formats for flexibility.
*   **Apriori ML Logic:** Generates association rules based on customizable thresholds (Support & Confidence).
*   **Interactive Predictor:** A smart search tool to predict "likely to be bought together" items for any specific product.
*   **Automated Business Insights:** Generates strategic store management recommendations (e.g., product bundling, shelf placement) based on analytical findings.
*   **Data Visualization:** Generates dynamic Support vs. Confidence scatter plots to visualize pattern significance.

## 📋 How It Works
1.  **Upload:** User uploads a retail transaction file (must contain `Member_number` and `itemDescription`).
2.  **Analysis:** The system cleans the data and applies the Apriori algorithm.
3.  **Dashboard:** Users can adjust sensitivity (Support/Confidence) via sliders and view actionable business insights.
4.  **Prediction:** Use the 'Product Combo Predictor' to query specific item associations instantly.

## 🛠 Installation & Usage

1.  **Clone the repository:**
    ```bash
    git clone <your-repo-url>
    cd basket_project
    ```
2.  **Create and activate virtual environment:**
    ```bash
    python -m venv venv
    venv\Scripts\activate
    ```
3.  **Install requirements:**
    ```bash
    pip install -r requirements.txt
    ```
4.  **Run migrations:**
    ```bash
    python manage.py migrate
    ```
5.  **Start the server:**
    ```bash
    python manage.py runserver
    ```

## 📈 Future Scope
*   **Report Generation:** Direct PDF/CSV export functionality for analytical reports.
*   **User Auth:** Login/Signup for history tracking.
*   **Advanced Visuals:** Implementation of interactive Network Graphs using `Plotly` or `Vis.js`.
