from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class Restaurant(BaseModel):

    id: str
    name: str
    city: str
    cuisine: str
    rating: float
    address: str


class MenuItem(BaseModel):

    id: str
    restaurant_id: str
    name: str
    price: float
    category: str


class Review(BaseModel):

    id: str
    restaurant_id: str
    text: str
    rating: float


class Coupon(BaseModel):

    id: str
    restaurant_id: Optional[str] = None    # None = city-wide coupon
    discount_percent: Optional[float] = None    
    cashback_amount: Optional[float] = None
    min_order_value: float
    expiry_date: str    # ISO date string


class Order(BaseModel):

    id: str
    user_id: str
    restaurant_id: str
    items: list[str]
    total_price: float
    amount_saved: float
    status: str
    placed_at: datetime     # when was this order placed


class UserProfile(BaseModel):

    id: str
    name: str
    email: str
    address: str
    city: str


class AgentState(BaseModel):

    # user input
    craving: str
    city: str
    budget: Optional[float] = None
    dietary_restrictions: Optional[list[str]] = None

    # discovery
    candidate_restaurants: list[Restaurant] = []
    retry_count: int = 0

    # review analysis
    review_insights: dict = {}

    # deal hunting
    deals_found: dict = {}

    # negotiation
    final_choice: Optional[dict] = None
    reasoning_trace: Optional[str] = None

    # human-in-the-loop + guardrail
    approval_status: Optional[str] = None    # "approved" | "rejected"  
    guardrail_status: Optional[str] = None   # "pass" | "fail"

    # order
    order_status: Optional[str] = None
    amount_saved: Optional[float] = None