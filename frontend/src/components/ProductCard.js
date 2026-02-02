import React from 'react';
import { IconStar, IconPackage, IconX } from '@tabler/icons-react';
import './ProductCard.css';

function ProductCard({ product, showFullDetails = true }) {
  return (
    <div className={`product-card ${showFullDetails ? 'full-details' : 'compact'}`}>
      {product.image_url && (
        <div className="product-image">
          <img src={product.image_url} alt={product.name} />
        </div>
      )}

      <div className="product-info">
        <div className="product-header">
          <h3 className="product-name">{product.name}</h3>
          {product.rating && (
            <div className="product-rating">
              <IconStar size={16} fill="#fbbf24" stroke="#fbbf24" />
              <span>{product.rating}</span>
            </div>
          )}
        </div>

        <div className="product-price">${product.price.toFixed(2)}</div>

        {product.collection && (
          <div className="product-collection">{product.collection} Collection</div>
        )}

        <div className="product-category">
          {product.category} · {product.subcategory}
        </div>

        {product.features && product.features.length > 0 && (
          <div className="product-features">
            {product.features.slice(0, 3).map((feature, idx) => (
              <span key={idx} className="feature-tag">{feature}</span>
            ))}
          </div>
        )}

        {product.stock !== undefined && (
          <div className={`product-stock ${product.in_stock ? 'in-stock' : 'out-of-stock'}`}>
            {product.in_stock ? (
              <>
                <IconPackage size={16} />
                <span>{product.stock} in stock</span>
              </>
            ) : (
              <>
                <IconX size={16} />
                <span>Out of stock</span>
              </>
            )}
          </div>
        )}

        <div className="product-sku">SKU: {product.sku}</div>
      </div>
    </div>
  );
}

export default ProductCard;
