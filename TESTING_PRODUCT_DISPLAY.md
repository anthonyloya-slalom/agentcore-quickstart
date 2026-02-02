# Testing Product Display Features

## Quick Test

Run the test script to verify the backend is working:

```bash
python test_product_display.py
```

This will show:
- ✅ Single product card JSON
- ✅ Product grid JSON (multiple products)
- ✅ Image URLs for all 6 products
- ✅ Stock and rating integration

## Testing with the UI

### 1. Start the Backend API

```bash
python api_server.py
```

The API will run on `http://localhost:5001`

### 2. Start the Frontend

In a new terminal:

```bash
cd frontend
npm start
```

The UI will open at `http://localhost:3000`

### 3. Test Product Card (Single Product)

Try these queries in the chat:

**Query 1**: "Tell me about SKU-216011"
- **Expected**: Product card with image showing Go Walk 6
- **Displays**: Full product details with image, price, rating, stock

**Query 2**: "Show me details for the Max Cushioning Elite"
- **Expected**: Product card for Max Cushioning Elite (SKU-220185)
- **Displays**: Product image, features, inventory status

**Query 3**: "What are the details on SKU-76576?"
- **Expected**: Product card for Work: Sure Track
- **Displays**: Work shoe with slip-resistant features

### 4. Test Product Grid (Multiple Products)

**Query 1**: "Search for shoes with memory foam"
- **Expected**: Grid showing 2 products with images
- **Displays**: Work: Sure Track + Summits Quick Getaway

**Query 2**: "Show me running shoes"
- **Expected**: Grid with Max Cushioning Elite
- **Displays**: Running category products

**Query 3**: "Browse walking shoes"
- **Expected**: Grid with Go Walk 6
- **Displays**: Walking category products

**Query 4**: "Find shoes with arch support"
- **Expected**: Grid showing products with arch support features
- **Displays**: Multiple products in grid format

### 5. Test Grid Limit

**Query**: "Show me all products"
- **Expected**: Grid with all 6 products (under the 8 limit)
- **Behavior**: Would show "Showing 8 of X" if more than 8 products

### 6. Test Inventory Integration

**Query**: "Check inventory for SKU-216011"
- **Expected**: May include product card with current stock levels
- **Displays**: Stock availability alongside product info

## Visual Checks

### Product Card (Single Product)
- [ ] Product image displays correctly
- [ ] Product name and price visible
- [ ] Rating badge shows (if available)
- [ ] Collection tag displays
- [ ] Features listed (up to 3)
- [ ] Stock status color-coded (green/red)
- [ ] SKU shown at bottom
- [ ] Hover effect works

### Product Grid (Multiple Products)
- [ ] Products display in responsive grid
- [ ] 2-4 columns based on screen size
- [ ] All product images load
- [ ] Product names, prices visible
- [ ] Stock badges color-coded
- [ ] Grid limits to 8 products max
- [ ] "Showing X of Y" displays if >8 results
- [ ] Hover effects on each card

### Responsive Design
- [ ] Desktop: 3-4 column grid
- [ ] Tablet: 2-3 column grid
- [ ] Mobile: 2 column grid
- [ ] Product cards stack on mobile
- [ ] Images scale appropriately

## Expected Behavior

### Product Card
- Shows when asking about a specific product by SKU or name
- Displays full product details with large image
- Shows real-time stock availability
- Includes customer rating if available

### Product Grid
- Shows when searching or browsing multiple products
- Limits to 8 products maximum
- Responsive grid layout
- Each card shows compact product info
- Clicking could expand to full details (future enhancement)

## Troubleshooting

### Images Not Loading
- **Issue**: Skechers CDN images may have CORS restrictions
- **Solution**: Images should load from Skechers CDN. If blocked, check browser console
- **Alternative**: In production, use Catalog API (Compass) image URLs

### Product Data Not Parsing
- **Issue**: JSON blocks not rendering as cards/grids
- **Check**: Browser console for parsing errors
- **Fix**: Verify MessageList.js regex patterns

### Grid Not Limiting to 8
- **Check**: ProductGrid.js slice(0, 8) logic
- **Verify**: Test with more than 8 products

### Stock Status Wrong
- **Check**: Inventory service data for the store
- **Verify**: InventoryService("STORE-001") has correct data

## Sample Products

All products have images and test data:

1. **SKU-216011**: Go Walk 6 - Iconic Vision ($75)
   - Category: Walking / Women's
   - Stock: 14 units
   - Rating: 4.8/5

2. **SKU-220185**: Max Cushioning Elite ($95)
   - Category: Running / Men's
   - Stock: 6 units
   - Rating: 5.0/5

3. **SKU-11930**: D'Lites - Biggest Fan ($85)
   - Category: Lifestyle / Women's
   - Stock: 5 units
   - Rating: 4.5/5

4. **SKU-76576**: Work: Sure Track ($65)
   - Category: Work / Women's
   - Stock: 12 units
   - Rating: 5.0/5

5. **SKU-232043**: Arch Fit - Motley ($90)
   - Category: Casual / Men's
   - Stock: 18 units
   - Rating: 4.7/5

6. **SKU-149057**: Summits - Quick Getaway ($70)
   - Category: Athletic / Women's
   - Stock: 0 units (out of stock)
   - No rating yet

## Success Criteria

✅ Product cards display with images for single product queries
✅ Product grids show up to 8 products for searches/browsing
✅ All product images load from CDN
✅ Stock status accurately reflects inventory
✅ Ratings display when available
✅ Responsive design works on mobile/tablet/desktop
✅ JSON parsing handles missing/optional fields
✅ No console errors when rendering products
