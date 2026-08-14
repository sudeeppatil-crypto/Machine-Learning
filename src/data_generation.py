import os
import random
import numpy as np
import pandas as pd
from faker import Faker

# Reproducibility
random.seed(42)
np.random.seed(42)

fake = Faker()
Faker.seed(42)

# Output directory
DATA_DIR = "data"
os.makedirs(DATA_DIR, exist_ok=True)

# ============================================================
# 1. CUSTOMERS DATASET
# ============================================================

NUM_CUSTOMERS = 5000

customers = pd.DataFrame({
    "customer_id": [f"CUST_{i:05d}" for i in range(1, NUM_CUSTOMERS + 1)],
    "customer_name": [fake.name() for _ in range(NUM_CUSTOMERS)],
    "age": np.random.randint(18, 65, NUM_CUSTOMERS),
    "gender": np.random.choice(
        ["Male", "Female", "Other"],
        NUM_CUSTOMERS,
        p=[0.48, 0.48, 0.04]
    ),
    "city": np.random.choice(
        ["Bangalore", "Mumbai", "Delhi", "Hyderabad", "Chennai", "Pune"],
        NUM_CUSTOMERS
    ),
    "membership_type": np.random.choice(
        ["Basic", "Plus", "Premium"],
        NUM_CUSTOMERS,
        p=[0.50, 0.30, 0.20]
    ),
    "signup_date": pd.to_datetime(
        np.random.choice(
            pd.date_range("2023-01-01", "2025-12-31"),
            NUM_CUSTOMERS
        )
    )
})

customers.to_csv(
    os.path.join(DATA_DIR, "customers.csv"),
    index=False
)

print(f"Customers dataset created: {customers.shape}")

# ============================================================
# 2. RESTAURANTS DATASET
# ============================================================

NUM_RESTAURANTS = 500

restaurants = pd.DataFrame({
    "restaurant_id": [
        f"REST_{i:04d}" for i in range(1, NUM_RESTAURANTS + 1)
    ],
    "restaurant_name": [
        fake.company() for _ in range(NUM_RESTAURANTS)
    ],
    "category": np.random.choice(
        [
            "Indian",
            "Chinese",
            "Italian",
            "Fast Food",
            "South Indian",
            "North Indian",
            "Biryani",
            "Desserts",
            "Healthy",
            "Cafe"
        ],
        NUM_RESTAURANTS
    ),
    "city": np.random.choice(
        [
            "Bangalore",
            "Mumbai",
            "Delhi",
            "Hyderabad",
            "Chennai",
            "Pune"
        ],
        NUM_RESTAURANTS
    ),
    "rating": np.round(
        np.random.uniform(3.0, 5.0, NUM_RESTAURANTS),
        1
    ),
    "avg_preparation_time": np.random.randint(
        10, 45, NUM_RESTAURANTS
    ),
    "price_range": np.random.choice(
        ["Budget", "Mid-Range", "Premium"],
        NUM_RESTAURANTS,
        p=[0.40, 0.45, 0.15]
    )
})

restaurants.to_csv(
    os.path.join(DATA_DIR, "restaurants.csv"),
    index=False
)

print(f"Restaurants dataset created: {restaurants.shape}")

# ============================================================
# 3. DRIVERS DATASET
# ============================================================

NUM_DRIVERS = 1000

drivers = pd.DataFrame({
    "driver_id": [
        f"DRIVER_{i:05d}" for i in range(1, NUM_DRIVERS + 1)
    ],
    "driver_name": [
        fake.name() for _ in range(NUM_DRIVERS)
    ],
    "age": np.random.randint(
        21, 55, NUM_DRIVERS
    ),
    "gender": np.random.choice(
        ["Male", "Female", "Other"],
        NUM_DRIVERS,
        p=[0.85, 0.14, 0.01]
    ),
    "city": np.random.choice(
        [
            "Bangalore",
            "Mumbai",
            "Delhi",
            "Hyderabad",
            "Chennai",
            "Pune"
        ],
        NUM_DRIVERS
    ),
    "vehicle_type": np.random.choice(
        ["Bike", "Scooter", "Electric Bike"],
        NUM_DRIVERS,
        p=[0.55, 0.30, 0.15]
    ),
    "driver_rating": np.round(
        np.random.uniform(3.5, 5.0, NUM_DRIVERS),
        1
    ),
    "experience_years": np.round(
        np.random.uniform(0.5, 10, NUM_DRIVERS),
        1
    ),
    "join_date": pd.to_datetime(
        np.random.choice(
            pd.date_range("2022-01-01", "2025-12-31"),
            NUM_DRIVERS
        )
    ),
    "availability_status": np.random.choice(
        ["Available", "Busy", "Offline"],
        NUM_DRIVERS,
        p=[0.45, 0.35, 0.20]
    )
})

drivers.to_csv(
    os.path.join(DATA_DIR, "drivers.csv"),
    index=False
)

print(f"Drivers dataset created: {drivers.shape}")

# ============================================================
# 4. ORDERS DATASET
# ============================================================

NUM_ORDERS = 50000

order_timestamps = pd.date_range(
    start="2025-01-01",
    end="2025-12-31 23:00:00",
    freq="h"
)

orders = pd.DataFrame({
    "order_id": [
        f"ORD_{i:06d}" for i in range(1, NUM_ORDERS + 1)
    ],
    "customer_id": np.random.choice(
        customers["customer_id"],
        NUM_ORDERS
    ),
    "restaurant_id": np.random.choice(
        restaurants["restaurant_id"],
        NUM_ORDERS
    ),
    "order_timestamp": np.random.choice(
        order_timestamps,
        NUM_ORDERS
    ),
    "order_amount": np.round(
        np.random.gamma(
            shape=4,
            scale=200,
            size=NUM_ORDERS
        ),
        2
    ),
    "number_of_items": np.random.randint(
        1, 8, NUM_ORDERS
    ),
    "weather": np.random.choice(
        ["Clear", "Cloudy", "Rainy", "Stormy"],
        NUM_ORDERS,
        p=[0.55, 0.20, 0.20, 0.05]
    ),
    "traffic_condition": np.random.choice(
        ["Low", "Medium", "High"],
        NUM_ORDERS,
        p=[0.30, 0.50, 0.20]
    ),
    "order_status": np.random.choice(
        [
            "Completed",
            "Cancelled by Customer",
            "Cancelled by Restaurant",
            "Failed"
        ],
        NUM_ORDERS,
        p=[0.88, 0.05, 0.04, 0.03]
    )
})

orders.to_csv(
    os.path.join(DATA_DIR, "orders.csv"),
    index=False
)

print(f"Orders dataset created: {orders.shape}")

# ============================================================
# 5. DELIVERIES DATASET
# ============================================================

NUM_DELIVERIES = NUM_ORDERS

delivery_orders = orders[[
    "order_id",
    "order_timestamp",
    "weather",
    "traffic_condition"
]].copy()

delivery_distance = np.round(
    np.random.gamma(
        shape=2.5,
        scale=2.5,
        size=NUM_DELIVERIES
    ),
    2
)

# Generate preparation time
preparation_time = np.random.randint(
    10,
    45,
    NUM_DELIVERIES
)

# Base delivery time
delivery_time = (
    10
    + (delivery_distance * 4)
    + preparation_time
)

# Traffic impact
traffic_impact = np.select(
    [
        delivery_orders["traffic_condition"] == "Low",
        delivery_orders["traffic_condition"] == "Medium",
        delivery_orders["traffic_condition"] == "High"
    ],
    [
        0,
        8,
        18
    ],
    default=0
)

# Weather impact
weather_impact = np.select(
    [
        delivery_orders["weather"] == "Clear",
        delivery_orders["weather"] == "Cloudy",
        delivery_orders["weather"] == "Rainy",
        delivery_orders["weather"] == "Stormy"
    ],
    [
        0,
        2,
        8,
        15
    ],
    default=0
)

# Random variation
random_delay = np.random.normal(
    0,
    5,
    NUM_DELIVERIES
)

delivery_time = np.round(
    delivery_time
    + traffic_impact
    + weather_impact
    + random_delay,
    2
)

# Make sure delivery time is positive
delivery_time = np.maximum(
    delivery_time,
    10
)

deliveries = pd.DataFrame({
    "delivery_id": [
        f"DEL_{i:06d}" for i in range(1, NUM_DELIVERIES + 1)
    ],
    "order_id": delivery_orders["order_id"].values,
    "driver_id": np.random.choice(
        drivers["driver_id"],
        NUM_DELIVERIES
    ),
    "delivery_distance_km": delivery_distance,
    "preparation_time_minutes": preparation_time,
    "delivery_time_minutes": delivery_time,
    "weather": delivery_orders["weather"].values,
    "traffic_condition": delivery_orders["traffic_condition"].values
})

deliveries.to_csv(
    os.path.join(DATA_DIR, "deliveries.csv"),
    index=False
)

print(f"Deliveries dataset created: {deliveries.shape}")

# ============================================================
# 6. REVIEWS DATASET
# ============================================================

# Around 80% of completed orders receive a review
completed_orders = orders[
    orders["order_status"] == "Completed"
].copy()

review_probability = np.random.rand(len(completed_orders))

review_orders = completed_orders[
    review_probability < 0.80
].copy()

NUM_REVIEWS = len(review_orders)

positive_reviews = [
    "Excellent food and very fast delivery",
    "Amazing experience, the food was delicious",
    "Great service and friendly delivery driver",
    "Food arrived hot and fresh",
    "Really enjoyed the meal, will order again",
    "Perfect delivery and excellent food",
    "Very good experience",
    "Loved the food and quick delivery",
    "Great restaurant and excellent service",
    "The food was fresh and tasty"
]

negative_reviews = [
    "Food arrived cold and late",
    "Very slow delivery and poor service",
    "The food was disappointing",
    "Order arrived much later than expected",
    "Food quality was poor",
    "The delivery was extremely late",
    "Restaurant took too long to prepare the food",
    "Food was cold when it arrived",
    "Very bad experience",
    "Not happy with the service"
]

neutral_reviews = [
    "Food was okay",
    "Average experience",
    "The order was acceptable",
    "Nothing special but it was fine",
    "Food was decent",
    "Delivery was normal",
    "It was an average experience",
    "The meal was satisfactory"
]

review_text = []
sentiments = []

for _ in range(NUM_REVIEWS):

    sentiment = np.random.choice(
        ["Positive", "Negative", "Neutral"],
        p=[0.65, 0.20, 0.15]
    )

    if sentiment == "Positive":
        review_text.append(
            random.choice(positive_reviews)
        )

    elif sentiment == "Negative":
        review_text.append(
            random.choice(negative_reviews)
        )

    else:
        review_text.append(
            random.choice(neutral_reviews)
        )

    sentiments.append(sentiment)


reviews = pd.DataFrame({
    "review_id": [
        f"REV_{i:06d}" for i in range(1, NUM_REVIEWS + 1)
    ],
    "order_id": review_orders["order_id"].values,
    "customer_id": review_orders["customer_id"].values,
    "restaurant_id": review_orders["restaurant_id"].values,
    "rating": np.random.choice(
        [1, 2, 3, 4, 5],
        NUM_REVIEWS,
        p=[0.05, 0.08, 0.12, 0.30, 0.45]
    ),
    "review_text": review_text,
    "sentiment": sentiments
})

reviews.to_csv(
    os.path.join(DATA_DIR, "reviews.csv"),
    index=False
)

print(f"Reviews dataset created: {reviews.shape}")

# ============================================================
# 7. PAYMENTS DATASET
# ============================================================

payment_methods = [
    "UPI",
    "Credit Card",
    "Debit Card",
    "Cash",
    "Wallet"
]

payment_statuses = [
    "Completed",
    "Failed",
    "Refunded"
]

payments = pd.DataFrame({
    "payment_id": [
        f"PAY_{i:06d}" for i in range(1, NUM_ORDERS + 1)
    ],

    "order_id": orders["order_id"].values,

    "payment_method": np.random.choice(
        payment_methods,
        NUM_ORDERS,
        p=[0.45, 0.20, 0.15, 0.10, 0.10]
    ),

    "payment_amount": orders["order_amount"].values,

    "payment_status": np.random.choice(
        payment_statuses,
        NUM_ORDERS,
        p=[0.94, 0.04, 0.02]
    ),

    "transaction_fee": np.round(
        orders["order_amount"].values * 0.02,
        2
    )
})

payments.to_csv(
    os.path.join(DATA_DIR, "payments.csv"),
    index=False
)

print(f"Payments dataset created: {payments.shape}")

# ============================================================
# 8. DATA VALIDATION
# ============================================================

print("\n========== DATA VALIDATION ==========")

datasets = {
    "Customers": customers,
    "Restaurants": restaurants,
    "Drivers": drivers,
    "Orders": orders,
    "Deliveries": deliveries,
    "Reviews": reviews,
    "Payments": payments
}

for name, df in datasets.items():
    print(f"\n{name}")
    print(f"Rows: {df.shape[0]}")
    print(f"Columns: {df.shape[1]}")
    print(f"Missing values: {df.isna().sum().sum()}")
    print(f"Duplicate rows: {df.duplicated().sum()}")