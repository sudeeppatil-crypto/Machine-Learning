# Prompt Engineering – Synthetic Uber Eats Dataset

## 1. P.T.C.F. Prompt

### Persona
You are a senior Python data engineer and machine learning mentor.

### Task
Create a Python script that generates realistic synthetic datasets for an Uber Eats marketplace analytics project.

### Context
The project requires seven related datasets:
Customers, Restaurants, Orders, Deliveries, Drivers, Reviews, and Payments.

The datasets must contain realistic marketplace attributes such as:
customer demographics, restaurant category, ratings, order amount,
delivery distance, delivery time, preparation time, tip amount,
timestamps, weather, traffic, customer reviews, and order status.

The datasets should be relational through identifiers such as:
customer_id, restaurant_id, order_id, and driver_id.

### Format
Generate clean, executable Python code using:
Pandas, NumPy and Faker.

Save every dataset as a CSV file inside a data/ directory.

Use random seeds so that the generated data is reproducible.

---

## 2. Role-Based Prompt

You are a senior machine learning engineer working on a
food-delivery marketplace analytics system.

Design synthetic data that can later support:

1. Customer segmentation
2. Restaurant segmentation
3. NLP sentiment analysis
4. Delivery-time prediction
5. Demand forecasting

Ensure that the generated variables have meaningful relationships
rather than being completely random.

For example:
- Higher traffic should generally increase delivery time.
- Longer delivery distance should generally increase delivery time.
- Rainy weather should generally increase delivery time.
- Restaurant preparation time should influence delivery time.

Generate production-quality Python code.

---

## 3. Few-Shot Prompt

Example 1:

Input:
Generate customer data for a food-delivery platform.

Expected output fields:
customer_id, customer_name, age, gender, city,
membership_type, signup_date

Example 2:

Input:
Generate restaurant data for a food-delivery platform.

Expected output fields:
restaurant_id, restaurant_name, category,
city, rating, avg_preparation_time, price_range

Example 3:

Input:
Generate delivery data linked to orders and drivers.

Expected output fields:
delivery_id, order_id, driver_id,
delivery_distance_km, preparation_time_minutes,
delivery_time_minutes, weather, traffic_condition

Based on these examples, generate all seven related datasets
with consistent identifiers and realistic relationships.

---

## 4. Structured Output Prompt

Generate the response in the following structure:

1. Dataset name
2. Number of records
3. Columns
4. Column descriptions
5. Relationships with other datasets
6. Python generation logic
7. CSV output location
8. Data validation checks

Do not generate unstructured explanations.

---

## Prompt Engineering Outcome

The prompts were used to guide the design of the synthetic
Uber Eats datasets.

The final Python implementation generates:

- Customers
- Restaurants
- Drivers
- Orders
- Deliveries
- Reviews
- Payments

The generated datasets are connected through common identifiers
and are designed to support the machine-learning tasks in the
remaining project phases.