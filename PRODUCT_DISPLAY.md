# Product Display Feature

## Overview

The retail companion now supports visual product displays with images in both single product cards and product grids (up to 8 products).

## How It Works

### Backend (Agent Tools)

The agent tools now return structured JSON data embedded in special code blocks:

```
```PRODUCT_CARD
{"sku": "...", "name": "...", "price": 75.00, "image_url": "...", ...}
```
```

or

```
```PRODUCT_GRID
[{"sku": "...", ...}, {"sku": "...", ...}, ...]
```
```

### Frontend (React Components)

The MessageList component parses these special blocks and renders:

- **ProductCard**: For single product details (get_product_details tool)
- **ProductGrid**: For product search results (search_products, browse_category tools)

## Updated Tools

### 1. get_product_details(sku)
Returns a PRODUCT_CARD block with full product information including:
- Product image
- Name, price, category
- Rating (if available)
- Collection
- Features
- Stock availability
- SKU

### 2. search_products(query)
Returns a PRODUCT_GRID block with up to 8 matching products showing:
- Product images in responsive grid
- Name, price, rating
- Stock status
- Quick product overview

### 3. browse_category(category)
Returns a PRODUCT_GRID block with products in the specified category.

## Product Data Structure

```json
{
  "sku": "SKU-216011",
  "name": "Go Walk 6 - Iconic Vision",
  "price": 75.00,
  "category": "Walking",
  "subcategory": "Women's",
  "image_url": "https://...",
  "colors": ["Navy/Grey", "Black/Pink", "Grey/White"],
  "sizes": ["6", "7", "8", "9", "10", "11"],
  "features": ["Air-Cooled Goga Mat insole", "ULTRA GO cushioning", "High-rebound cushioning"],
  "collection": "Go Walk",
  "stock": 15,
  "in_stock": true,
  "rating": 4.8
}
```

## Grid Behavior

- **Maximum 8 products**: Product grids automatically limit to 8 products
- **Responsive**: Grid adapts to screen size:
  - Desktop: 3-4 columns
  - Tablet: 2-3 columns
  - Mobile: 2 columns
- **Overflow notice**: Shows "Showing 8 of X products" if more results exist

## Example Queries

### Single Product
**User**: "Tell me about SKU-216011"

**Response**: Shows product card with image, full details, and stock information.

### Multiple Products
**User**: "Show me running shoes"

**Response**: Shows grid of up to 8 running shoes with images.

### Category Browse
**User**: "Browse walking shoes"

**Response**: Shows grid of walking category products.

## Styling

All product displays use the purple/violet gradient theme:
- Product cards have hover effects
- Stock status color-coded (green = in stock, red = out of stock)
- Rating badges with yellow star icons
- Collection tags in purple

## Image URLs

Currently using Skechers CDN URLs for product images:
```
https://www.skechers.com/dw/image/v2/BDCN_PRD/on/demandware.static/-/Sites-skechers-master/default/...
```

In production, these would come from the Catalog API (Compass).

## Future Enhancements

1. **Click to view details**: Make grid items clickable to show full product details
2. **Color variants**: Show all color options with image swapping
3. **Size selection**: Interactive size picker
4. **Add to cart**: Integration with POS system
5. **Product comparisons**: Side-by-side comparison view
6. **Image zoom**: Magnify product images
7. **Related products**: Show cross-sell/upsell in same grid format
