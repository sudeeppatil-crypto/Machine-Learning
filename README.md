# Uber Eats Operational & Customer Intelligence System


## Project Overview


This project is an end-to-end Machine Learning and Analytics solution built for a food delivery marketplace similar to Uber Eats.


The objective is to use customer, restaurant, order, delivery, and review data to generate actionable business insights through:


- Customer segmentation
- Restaurant segmentation
- Customer sentiment analysis
- Delivery time prediction
- Hourly order demand forecasting
- Integrated business recommendations


The project follows the complete analytics workflow:


**Raw Data → Data Preparation → Feature Engineering → Modeling → Evaluation → Business Insights**


---


# Business Objectives


The project aims to answer the following business questions:


- Which customer segments generate the most value?
- Which restaurants require operational attention?
- What are the major drivers of negative customer experiences?
- Which factors have the greatest impact on delivery time?
- When is order demand expected to be highest?
- How can demand forecasts help improve delivery capacity planning?


---


# Dataset


A synthetic food delivery dataset was generated for this project.


The dataset includes:


| Dataset | Description |
|---|---|
| `customers.csv` | Customer demographics and membership information |
| `restaurants.csv` | Restaurant information, category and location |
| `orders.csv` | Order amount, timestamp, weather, traffic and order status |
| `deliveries.csv` | Delivery distance, preparation time and delivery time |
| `drivers.csv` | Driver-related information |
| `reviews.csv` | Customer ratings, review text and sentiment |
| `payments.csv` | Payment and transaction information |


Detailed column descriptions are available in:


```text
data_dictionary.md
Project Structure
ML_capstone/
│
├── data/
│   ├── customers.csv
│   ├── deliveries.csv
│   ├── drivers.csv
│   ├── orders.csv
│   ├── payments.csv
│   ├── restaurants.csv
│   └── reviews.csv
│
├── notebooks/
│   ├── 02_segmentation.ipynb
│   ├── 03_NLP_customer_feedback.ipynb
│   ├── 04_Regression_Modeling.ipynb
│   ├── 05_Hourly_Demand_Forecasting.ipynb
│   └── 06_Integrated_pipeline.ipynb
│
├── outputs/
│   ├── models/
│   ├── plots/
│   └── reports/
│
├── prompts/
│   └── data_generation_prompts.md
│
├── src/
│   └── data_generation.py
│
├── data_dictionary.md
├── requirements.txt
└── README.md
Machine Learning Components
1. Customer Segmentation

Customer-level features were engineered using order and review data:

Total orders
Total spending
Average order value
Ordering frequency
Average rating
Weekend orders
Late-night orders
Techniques Used
StandardScaler
K-Means Clustering
DBSCAN
Silhouette Score
PCA
Final Customer Segments
Segment	Customers	Revenue Contribution	Average Spending
High-Value Frequent Customers	2,178	57.32%	9,259.24
Low-Engagement Customers	2,822	42.68%	5,321.82
Key Insight

Although High-Value Frequent Customers represent fewer customers, they generate approximately 57.32% of total customer revenue.

This segment should be prioritized through retention programs, personalized offers and loyalty strategies.

2. Restaurant Segmentation

Restaurant-level features included:

Total orders
Revenue
Average rating
Average preparation time
Average delivery time
Cancellation rate
Techniques Used
StandardScaler
K-Means Clustering
DBSCAN
PCA
Final Segments
High-Performing Restaurants
Lower-Performing Restaurants

The restaurant segmentation helps identify operational differences and restaurants that may require further investigation.

3. Customer Sentiment Analysis

Customer reviews were processed using a traditional NLP pipeline.

Text Preprocessing
Lowercasing
Tokenization
Punctuation removal
Stop-word removal
Lemmatization
Feature Extraction

Reviews were converted into numerical features using:

TF-IDF

Models
Logistic Regression
Support Vector Machine
Evaluation

Models were evaluated using:

Accuracy
Precision
Recall
F1-score
Confusion Matrix

The final sentiment analysis outputs are used to identify customer satisfaction patterns and major negative feedback themes.

4. Delivery Time Prediction

The target variable was:

delivery_time_minutes
Features Included
Delivery distance
Preparation time
Traffic condition
Weather condition
Other engineered delivery-related features
Models Compared
Linear Regression
Ridge Regression
Random Forest Regressor
Model Performance
Model	MAE	RMSE	R² Score
Linear Regression	3.96	4.99	0.942
Ridge Regression	3.96	4.99	0.942
Random Forest	4.48	5.65	0.926
Final Model

Linear Regression was selected as the final model.

Important Delivery Drivers

The analysis identified the following important factors:

High traffic condition
Stormy weather
Delivery distance
Preparation time

These findings can help the business identify conditions associated with longer delivery times.

5. Hourly Demand Forecasting

Orders were aggregated into hourly order demand.

Analysis Performed
Hourly demand analysis
Daily demand analysis
Weekend analysis
Time-series decomposition
ADF stationarity test
Chronological train-test validation
Models Compared
ARIMA(1,0,0)
ARIMA(0,0,1)
ARIMA(1,0,1)
Prophet
Model Comparison
Model	MAE	RMSE	MAPE
Prophet	1.872	2.342	48.14%
ARIMA(1,0,1)	1.877	2.339	47.31%
ARIMA(0,0,1)	1.877	2.339	47.31%
ARIMA(1,0,0)	1.877	2.339	47.31%
Final Model

ARIMA(1,0,1) was selected as the final forecasting model.

Although Prophet achieved a marginally lower MAE, ARIMA(1,0,1) achieved the best RMSE and MAPE.

Demand Insights
Top peak hour: 16:00
Average demand during the top peak hour: 5.88 orders/hour
Highest-demand day: Monday
Weekend average demand: 5.65 orders/hour

These insights can support delivery capacity planning and operational scheduling.

Final Model Summary
Business Problem	Final Model / Method	Key Result
Customer Segmentation	K-Means (K=2)	High-value segment generates 57.32% of revenue
Restaurant Segmentation	K-Means (K=2)	Two restaurant performance segments identified
Sentiment Analysis	Logistic Regression	Customer review sentiment classification
Delivery Time Prediction	Linear Regression	R² = 0.942
Demand Forecasting	ARIMA(1,0,1)	RMSE = 2.34
Business Recommendations
Customer Strategy

High-Value Frequent Customers generate approximately 57.32% of revenue.

Recommended actions:

Loyalty rewards
Personalized promotions
Premium membership benefits
Retention campaigns
Restaurant Strategy

Restaurant segmentation should be used to monitor:

Cancellation rates
Preparation times
Delivery performance
Revenue contribution

Restaurants showing weaker operational performance should be investigated for potential improvements.

Delivery Operations

Delivery delays are strongly associated with:

High traffic
Stormy weather
Longer delivery distances
Longer preparation times

Recommended actions:

Increase driver availability during high-traffic periods
Improve restaurant preparation workflows
Use demand and delivery predictions for better driver allocation
Demand Planning

The highest average demand was observed around 16:00, while Monday showed the highest demand among days of the week.

Recommended actions:

Plan rider capacity around high-demand hours
Use forecasts for driver scheduling
Monitor predicted demand spikes and deploy additional delivery capacity
Key Business Impact

This system can help a food delivery platform move from reactive decision-making toward data-driven operations.

The integrated workflow can support:

Customer Segmentation
        ↓
Targeted Retention Strategy
        ↓
Sentiment Analysis
        ↓
Identify Customer Experience Issues
        ↓
Delivery Time Prediction
        ↓
Improve Operational Planning
        ↓
Demand Forecasting
        ↓
Optimize Driver Capacity
Model Limitations

The project has the following limitations:

The dataset is synthetic and may not capture all real-world customer behavior.
Customer and restaurant segmentation may change as new data becomes available.
Forecast accuracy can be affected by unexpected events.
The forecasting dataset contains relatively low hourly order volumes, making percentage-based MAPE sensitive when actual demand is small.
External factors such as promotions, holidays and competitor activity were not fully modeled.
Model performance should be continuously monitored in a production environment.
Future Improvements

Possible future enhancements include:

Using real-time data pipelines
Hyperparameter tuning
Testing additional forecasting models
Including holiday and promotion information
Adding geographic demand forecasting
Using BERT or Transformer-based sentiment models
Deploying the system using Streamlit or FastAPI
Building an automated retraining pipeline
Technologies Used
Python
Pandas
NumPy
Scikit-learn
Statsmodels
Prophet
NLTK
Matplotlib
Seaborn
Joblib
Git
How to Run
1. Clone the Repository
git clone <repository-url>
cd ML_capstone
2. Create a Virtual Environment
python -m venv .venv

Activate it:

Linux/macOS
source .venv/bin/activate
Windows
.venv\Scripts\activate
3. Install Dependencies
pip install -r requirements.txt
4. Run the Notebooks

Run the notebooks in sequence:

02_segmentation.ipynb
03_NLP_customer_feedback.ipynb
04_Regression_Modeling.ipynb
05_Hourly_Demand_Forecasting.ipynb
06_Integrated_pipeline.ipynb
Author

Sudeep Suresh Patil

Trainee Data Analyst – Machine Learning Focus
