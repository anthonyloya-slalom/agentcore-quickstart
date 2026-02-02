import React, { useState } from 'react';
import {
  IconTool,
  IconX,
  IconBox,
  IconSearch,
  IconFileDescription,
  IconStar,
  IconTrendingUp,
  IconShoppingCart,
  IconCategory
} from '@tabler/icons-react';
import './ToolsPanel.css';

const TOOLS = [
  {
    name: 'check_inventory',
    icon: IconBox,
    description: 'Check inventory availability for products by SKU with optional size and color filters',
    parameters: [
      { name: 'sku', type: 'string', required: true, description: 'Product SKU (e.g., "SKU-216011")' },
      { name: 'size', type: 'string', required: false, description: 'Shoe size (e.g., "9", "10")' },
      { name: 'color', type: 'string', required: false, description: 'Color variant (e.g., "Black", "Navy/Grey")' }
    ],
    example: '"Check if we have size 9 Go Walk 6 in Navy"'
  },
  {
    name: 'search_products',
    icon: IconSearch,
    description: 'Search for products by name, category, or features',
    parameters: [
      { name: 'query', type: 'string', required: true, description: 'Search term (e.g., "running shoes", "arch support")' }
    ],
    example: '"Find me running shoes with good cushioning"'
  },
  {
    name: 'get_product_details',
    icon: IconFileDescription,
    description: 'Get comprehensive details for a specific product including features, reviews, and inventory',
    parameters: [
      { name: 'sku', type: 'string', required: true, description: 'Product SKU' }
    ],
    example: '"Tell me more about SKU-216011"'
  },
  {
    name: 'get_customer_reviews',
    icon: IconStar,
    description: 'Get customer reviews, ratings, and fit feedback for products',
    parameters: [
      { name: 'sku', type: 'string', required: true, description: 'Product SKU' },
      { name: 'limit', type: 'integer', required: false, description: 'Maximum reviews to show (default: 3)' }
    ],
    example: '"What do customers say about the Max Cushioning Elite?"'
  },
  {
    name: 'suggest_upsell',
    icon: IconTrendingUp,
    description: 'Suggest premium alternatives and higher-value products for upselling',
    parameters: [
      { name: 'sku', type: 'string', required: true, description: 'Product SKU customer is viewing' }
    ],
    example: '"What premium options are similar to Go Walk 6?"'
  },
  {
    name: 'suggest_cross_sell',
    icon: IconShoppingCart,
    description: 'Suggest complementary products that pair well with the selected item',
    parameters: [
      { name: 'sku', type: 'string', required: true, description: 'Product SKU customer is interested in' }
    ],
    example: '"What goes well with the Arch Fit shoes?"'
  },
  {
    name: 'browse_category',
    icon: IconCategory,
    description: 'Browse and display all products in a specific category',
    parameters: [
      { name: 'category', type: 'string', required: true, description: 'One of: Walking, Running, Work, Casual, Lifestyle, Athletic' }
    ],
    example: '"Show me all walking shoes"'
  }
];

function ToolCard({ tool, isExpanded, onToggle }) {
  const Icon = tool.icon;

  return (
    <div className={`tool-card ${isExpanded ? 'expanded' : ''}`}>
      <div className="tool-card-header" onClick={onToggle}>
        <div className="tool-icon">
          <Icon size={20} />
        </div>
        <div className="tool-info">
          <h3 className="tool-name">{tool.name}</h3>
          <p className="tool-description">{tool.description}</p>
        </div>
        <div className={`tool-expand-icon ${isExpanded ? 'rotated' : ''}`}>
          <svg width="16" height="16" viewBox="0 0 16 16" fill="none">
            <path d="M4 6L8 10L12 6" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round"/>
          </svg>
        </div>
      </div>

      {isExpanded && (
        <div className="tool-card-body">
          <div className="tool-section">
            <h4>Parameters</h4>
            <div className="parameters-list">
              {tool.parameters.map((param, idx) => (
                <div key={idx} className="parameter-item">
                  <div className="parameter-header">
                    <code className="parameter-name">{param.name}</code>
                    <span className="parameter-type">{param.type}</span>
                    {param.required && <span className="parameter-required">required</span>}
                  </div>
                  <p className="parameter-description">{param.description}</p>
                </div>
              ))}
            </div>
          </div>

          <div className="tool-section">
            <h4>Example Prompt</h4>
            <div className="example-prompt">
              {tool.example}
            </div>
          </div>
        </div>
      )}
    </div>
  );
}

function ToolsPanel({ isOpen, onClose }) {
  const [expandedTool, setExpandedTool] = useState(null);

  if (!isOpen) return null;

  return (
    <div className="tools-panel-overlay" onClick={onClose}>
      <div className="tools-panel" onClick={e => e.stopPropagation()}>
        <div className="tools-panel-header">
          <div className="tools-panel-title">
            <IconTool size={24} />
            <h2>Available Tools</h2>
          </div>
          <button className="tools-panel-close" onClick={onClose}>
            <IconX size={20} />
          </button>
        </div>

        <div className="tools-panel-subtitle">
          <p>These are the tools the AI agent can use to help you. Click on a tool to see its parameters and usage examples.</p>
        </div>

        <div className="tools-panel-content">
          {TOOLS.map((tool, idx) => (
            <ToolCard
              key={idx}
              tool={tool}
              isExpanded={expandedTool === idx}
              onToggle={() => setExpandedTool(expandedTool === idx ? null : idx)}
            />
          ))}
        </div>

        <div className="tools-panel-footer">
          <span className="tools-count">{TOOLS.length} tools available</span>
        </div>
      </div>
    </div>
  );
}

export default ToolsPanel;
