"""Reviews service - Mock implementation for POC, interface for Reviews API"""
from typing import List, Optional
from models.product import ProductReview


class ReviewsService:
    """
    Mock implementation for POC
    TODO: Replace with actual Customer Reviews API integration
    """

    def __init__(self):
        self._mock_reviews = self._generate_mock_reviews()

    def _generate_mock_reviews(self) -> List[ProductReview]:
        """Generate realistic customer reviews"""
        return [
            # Go Walk 6 reviews
            ProductReview(
                product_sku="SKU-216011",
                rating=4.8,
                review_text="Most comfortable walking shoes I've ever owned! Perfect for my daily walks. The arch support is excellent.",
                reviewer_name="Linda M.",
                date="2026-01-15",
                verified_purchase=True,
                size_purchased="8",
                fit_feedback="true_to_size"
            ),
            ProductReview(
                product_sku="SKU-216011",
                rating=5.0,
                review_text="I'm on my feet all day as a nurse and these are lifesavers. Machine washable is a huge plus!",
                reviewer_name="Sarah K.",
                date="2026-01-20",
                verified_purchase=True,
                size_purchased="9",
                fit_feedback="true_to_size"
            ),
            ProductReview(
                product_sku="SKU-216011",
                rating=4.5,
                review_text="Great shoes but recommend going up half a size if you have wide feet.",
                reviewer_name="Jennifer L.",
                date="2026-01-22",
                verified_purchase=True,
                size_purchased="7",
                fit_feedback="runs_small"
            ),
            # Max Cushioning Elite reviews
            ProductReview(
                product_sku="SKU-220185",
                rating=4.9,
                review_text="Amazing cushioning for running! Feels like walking on clouds. Great for long distance.",
                reviewer_name="Michael T.",
                date="2026-01-18",
                verified_purchase=True,
                size_purchased="10",
                fit_feedback="true_to_size"
            ),
            ProductReview(
                product_sku="SKU-220185",
                rating=5.0,
                review_text="Best running shoes I've purchased. The responsive cushioning really helps with my knee pain.",
                reviewer_name="David R.",
                date="2026-01-25",
                verified_purchase=True,
                size_purchased="11",
                fit_feedback="true_to_size"
            ),
            # D'Lites reviews
            ProductReview(
                product_sku="SKU-11930",
                rating=4.7,
                review_text="Love the retro style! Very comfortable and gets lots of compliments.",
                reviewer_name="Ashley W.",
                date="2026-01-10",
                verified_purchase=True,
                size_purchased="8",
                fit_feedback="true_to_size"
            ),
            ProductReview(
                product_sku="SKU-11930",
                rating=4.8,
                review_text="Stylish and comfortable. Perfect for casual wear. True to size.",
                reviewer_name="Maria G.",
                date="2026-01-28",
                verified_purchase=True,
                size_purchased="7",
                fit_feedback="true_to_size"
            ),
            # Work: Sure Track reviews
            ProductReview(
                product_sku="SKU-76576",
                rating=4.9,
                review_text="Perfect work shoes for restaurant staff. Slip-resistant and comfortable for 8+ hour shifts.",
                reviewer_name="Carlos M.",
                date="2026-01-12",
                verified_purchase=True,
                size_purchased="9",
                fit_feedback="true_to_size"
            ),
            ProductReview(
                product_sku="SKU-76576",
                rating=5.0,
                review_text="Best work shoes I've had. The memory foam makes a huge difference during long shifts.",
                reviewer_name="Patricia H.",
                date="2026-01-26",
                verified_purchase=True,
                size_purchased="8",
                fit_feedback="true_to_size"
            ),
            # Arch Fit reviews
            ProductReview(
                product_sku="SKU-232043",
                rating=4.9,
                review_text="The arch support is incredible. My plantar fasciitis pain has significantly decreased.",
                reviewer_name="Robert J.",
                date="2026-01-14",
                verified_purchase=True,
                size_purchased="10",
                fit_feedback="true_to_size"
            ),
            ProductReview(
                product_sku="SKU-232043",
                rating=5.0,
                review_text="Podiatrist recommended these and I'm so glad I listened. Super comfortable all day.",
                reviewer_name="James P.",
                date="2026-01-23",
                verified_purchase=True,
                size_purchased="11",
                fit_feedback="true_to_size"
            ),
        ]

    def get_reviews(self, sku: str) -> List[ProductReview]:
        """Get all reviews for a product"""
        return [review for review in self._mock_reviews if review.product_sku == sku]

    def get_average_rating(self, sku: str) -> Optional[float]:
        """Get average rating for a product"""
        reviews = self.get_reviews(sku)
        if not reviews:
            return None
        return sum(r.rating for r in reviews) / len(reviews)

    def get_fit_summary(self, sku: str) -> dict:
        """Get sizing/fit summary for a product"""
        reviews = self.get_reviews(sku)
        if not reviews:
            return {}

        fit_counts = {"true_to_size": 0, "runs_small": 0, "runs_large": 0}
        for review in reviews:
            if review.fit_feedback:
                fit_counts[review.fit_feedback] += 1

        total = sum(fit_counts.values())
        if total == 0:
            return {}

        return {
            "total_reviews": len(reviews),
            "fit_percentages": {
                k: round(v / total * 100, 1) for k, v in fit_counts.items()
            },
            "recommendation": max(fit_counts, key=fit_counts.get)
        }


# TODO: Real Reviews API integration
# class CustomerReviewsService(ReviewsService):
#     """Real implementation using Customer Reviews API"""
#
#     def __init__(self, api_key: str, base_url: str):
#         self.api_key = api_key
#         self.base_url = base_url
#
#     def get_reviews(self, sku: str) -> List[ProductReview]:
#         # Call Reviews API
#         # GET {base_url}/reviews?product_sku={sku}
#         pass
