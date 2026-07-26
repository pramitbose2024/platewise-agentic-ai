# PlateWise data schemas

## Restaurant
- id, name, city, cuisine, rating, address

## MenuItem
- id, restaurant_id, name, price, category

## Review
- id, restaurant_id, text, rating

## Coupon
- id, restaurant_id (nullable = city-wide), discount_percent, cashback_amount, min_order_value, expiry_date

## Order
- id, user_id, restaurant_id, items, total_price, amount_saved, status, created_at

## UserProfile
- id, name, email, address, city

## AgentState (shared LangGraph state)
- craving, city, budget, dietary_restrictions
- candidate_restaurants, retry_count
- review_insights, deals_found
- final_choice, reasoning_trace
- approval_status, guardrail_status
- order_status, amount_saved