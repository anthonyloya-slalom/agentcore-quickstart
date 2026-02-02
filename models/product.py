"""Product models for Skechers retail companion"""
from dataclasses import dataclass
from typing import Optional, List


@dataclass
class Product:
    """Product from Catalog API (Compass)"""
    sku: str
    name: str
    category: str
    subcategory: str
    price: float
    description: str
    colors: List[str]
    sizes: List[str]
    features: List[str]
    style_number: str
    collection: Optional[str] = None
    image_url: Optional[str] = None


@dataclass
class InventoryItem:
    """Inventory from GarPAC"""
    sku: str
    store_id: str
    size: str
    color: str
    quantity_on_hand: int
    quantity_available: int  # Available to sell (excluding holds/damaged)
    location: str  # "FLOOR" or "BACKROOM"
    last_updated: str


@dataclass
class ProductReview:
    """Customer review from Reviews API"""
    product_sku: str
    rating: float  # 1-5
    review_text: str
    reviewer_name: str
    date: str
    verified_purchase: bool
    size_purchased: Optional[str] = None
    fit_feedback: Optional[str] = None  # "true_to_size", "runs_small", "runs_large"


@dataclass
class PurchaseHistory:
    """Customer purchase from loyalty system"""
    customer_id: str
    order_id: str
    product_sku: str
    size: str
    color: str
    price_paid: float
    purchase_date: str
    store_id: str
