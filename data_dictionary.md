# Uber Eats ML Project – Data Dictionary

## Customers

| Column | Description |
|---|---|
| customer_id | Unique customer identifier |
| customer_name | Customer name |
| age | Customer age |
| gender | Customer gender |
| city | Customer city |
| membership_type | Basic, Plus or Premium membership |
| signup_date | Date the customer joined the platform |

## Restaurants

| Column | Description |
|---|---|
| restaurant_id | Unique restaurant identifier |
| restaurant_name | Restaurant name |
| category | Restaurant/food category |
| city | Restaurant city |
| rating | Restaurant rating |
| avg_preparation_time | Average food preparation time in minutes |
| price_range | Budget, Mid-Range or Premium |

## Drivers

| Column | Description |
|---|---|
| driver_id | Unique driver identifier |
| driver_name | Driver name |
| age | Driver age |
| gender | Driver gender |
| city | Driver city |
| vehicle_type | Type of delivery vehicle |
| driver_rating | Driver rating |
| experience_years | Driver experience |
| join_date | Date driver joined |
| availability_status | Current availability status |

## Orders

| Column | Description |
|---|---|
| order_id | Unique order identifier |
| customer_id | Customer who placed the order |
| restaurant_id | Restaurant receiving the order |
| order_timestamp | Date and time of order |
| order_amount | Total order amount |
| number_of_items | Number of items ordered |
| weather | Weather condition |
| traffic_condition | Traffic condition |
| order_status | Current order status |

## Deliveries

| Column | Description |
|---|---|
| delivery_id | Unique delivery identifier |
| order_id | Associated order |
| driver_id | Driver assigned to delivery |
| delivery_distance_km | Delivery distance in kilometers |
| preparation_time_minutes | Food preparation time |
| delivery_time_minutes | Total delivery time |
| weather | Weather during delivery |
| traffic_condition | Traffic during delivery |

## Reviews

| Column | Description |
|---|---|
| review_id | Unique review identifier |
| order_id | Associated order |
| customer_id | Customer who submitted review |
| restaurant_id | Restaurant being reviewed |
| rating | Customer rating |
| review_text | Customer written feedback |
| sentiment | Synthetic sentiment label |

## Payments

| Column | Description |
|---|---|
| payment_id | Unique payment identifier |
| order_id | Associated order |
| payment_method | Payment method used |
| payment_amount | Amount paid |
| payment_status | Payment status |
| transaction_fee | Platform transaction fee |