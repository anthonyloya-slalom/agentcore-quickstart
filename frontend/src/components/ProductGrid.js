import React from 'react';
import ProductCard from './ProductCard';
import './ProductGrid.css';

function ProductGrid({ products }) {
  // Limit to 8 products max
  const displayProducts = products.slice(0, 8);

  return (
    <div className="product-grid-wrapper">
      <div className="product-grid">
        {displayProducts.map((product, idx) => (
          <ProductCard key={product.sku || idx} product={product} showFullDetails={false} />
        ))}
      </div>
      {products.length > 8 && (
        <div className="grid-overflow-notice">
          Showing 8 of {products.length} products
        </div>
      )}
    </div>
  );
}

export default ProductGrid;
