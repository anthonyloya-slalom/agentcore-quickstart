"""Inventory service - Mock implementation for POC, interface for GarPAC integration"""
from typing import List, Optional
from models.product import InventoryItem


class InventoryService:
    """
    Mock implementation for POC
    TODO: Replace with actual GarPAC API integration
    """

    def __init__(self, store_id: str):
        self.store_id = store_id
        # Mock inventory data
        self._mock_inventory = self._generate_mock_data()

    def _generate_mock_data(self) -> List[InventoryItem]:
        """Generate realistic mock inventory for Skechers products"""
        return [
            # Go Walk sneakers
            InventoryItem(
                sku="SKU-216011",
                store_id=self.store_id,
                size="8",
                color="Navy/Grey",
                quantity_on_hand=5,
                quantity_available=5,
                location="FLOOR",
                last_updated="2026-01-29T10:30:00Z"
            ),
            InventoryItem(
                sku="SKU-216011",
                store_id=self.store_id,
                size="9",
                color="Navy/Grey",
                quantity_on_hand=3,
                quantity_available=3,
                location="FLOOR",
                last_updated="2026-01-29T10:30:00Z"
            ),
            InventoryItem(
                sku="SKU-216011",
                store_id=self.store_id,
                size="10",
                color="Navy/Grey",
                quantity_on_hand=8,
                quantity_available=6,  # 2 on hold
                location="BACKROOM",
                last_updated="2026-01-29T10:30:00Z"
            ),
            # Max Cushioning Elite
            InventoryItem(
                sku="SKU-220185",
                store_id=self.store_id,
                size="9",
                color="Black/White",
                quantity_on_hand=4,
                quantity_available=4,
                location="FLOOR",
                last_updated="2026-01-29T09:15:00Z"
            ),
            InventoryItem(
                sku="SKU-220185",
                store_id=self.store_id,
                size="10",
                color="Black/White",
                quantity_on_hand=2,
                quantity_available=2,
                location="FLOOR",
                last_updated="2026-01-29T09:15:00Z"
            ),
            # D'Lites
            InventoryItem(
                sku="SKU-11930",
                store_id=self.store_id,
                size="7",
                color="White/Silver",
                quantity_on_hand=6,
                quantity_available=6,
                location="FLOOR",
                last_updated="2026-01-29T08:00:00Z"
            ),
            InventoryItem(
                sku="SKU-11930",
                store_id=self.store_id,
                size="8",
                color="White/Silver",
                quantity_on_hand=4,
                quantity_available=4,
                location="FLOOR",
                last_updated="2026-01-29T08:00:00Z"
            ),
            # Work: Sure Track
            InventoryItem(
                sku="SKU-76576",
                store_id=self.store_id,
                size="8",
                color="Black",
                quantity_on_hand=7,
                quantity_available=7,
                location="FLOOR",
                last_updated="2026-01-29T07:30:00Z"
            ),
            InventoryItem(
                sku="SKU-76576",
                store_id=self.store_id,
                size="9",
                color="Black",
                quantity_on_hand=5,
                quantity_available=5,
                location="BACKROOM",
                last_updated="2026-01-29T07:30:00Z"
            ),
        ]

    def check_inventory(self, sku: str, size: Optional[str] = None,
                       color: Optional[str] = None) -> List[InventoryItem]:
        """
        Check inventory for a product

        Args:
            sku: Product SKU
            size: Optional size filter
            color: Optional color filter

        Returns:
            List of inventory items matching criteria
        """
        results = [item for item in self._mock_inventory if item.sku == sku]

        if size:
            results = [item for item in results if item.size == size]

        if color:
            results = [item for item in results if item.color == color]

        return results

    def get_total_available(self, sku: str, size: Optional[str] = None) -> int:
        """Get total available quantity for a product"""
        items = self.check_inventory(sku, size=size)
        return sum(item.quantity_available for item in items)

    def search_by_location(self, location: str) -> List[InventoryItem]:
        """Get all inventory in a specific location (FLOOR or BACKROOM)"""
        return [item for item in self._mock_inventory if item.location == location]


# TODO: Real GarPAC integration
# class GarPACInventoryService(InventoryService):
#     """Real implementation using GarPAC API"""
#
#     def __init__(self, store_id: str, api_key: str, base_url: str):
#         self.store_id = store_id
#         self.api_key = api_key
#         self.base_url = base_url
#
#     def check_inventory(self, sku: str, size: Optional[str] = None,
#                        color: Optional[str] = None) -> List[InventoryItem]:
#         # Call GarPAC API
#         # GET {base_url}/inventory?store_id={store_id}&sku={sku}
#         # Parse response and return InventoryItem objects
#         pass
