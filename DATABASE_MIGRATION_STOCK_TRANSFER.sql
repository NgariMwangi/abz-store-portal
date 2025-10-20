-- Database Migration for Stock Transfer Enhancement
-- This migration adds the stock_transfers table and updates stock_transactions table

-- Step 1: Create the stock_transfers table
CREATE TABLE IF NOT EXISTS stock_transfers (
    id SERIAL PRIMARY KEY,
    from_branch_product_id INTEGER NOT NULL REFERENCES branch_products(id),
    to_branch_product_id INTEGER NOT NULL REFERENCES branch_products(id),
    catalog_product_id INTEGER NOT NULL REFERENCES product_catalog(id),
    quantity NUMERIC(10, 3) NOT NULL,
    initiated_by INTEGER NOT NULL REFERENCES users(id),
    status VARCHAR(50) DEFAULT 'completed',
    notes TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Step 2: Add stock_transfer_id column to stock_transactions table
ALTER TABLE stock_transactions 
ADD COLUMN IF NOT EXISTS stock_transfer_id INTEGER REFERENCES stock_transfers(id);

-- Step 3: Create indexes for better performance
CREATE INDEX IF NOT EXISTS idx_stock_transfers_from_branch 
ON stock_transfers(from_branch_product_id);

CREATE INDEX IF NOT EXISTS idx_stock_transfers_to_branch 
ON stock_transfers(to_branch_product_id);

CREATE INDEX IF NOT EXISTS idx_stock_transfers_catalog 
ON stock_transfers(catalog_product_id);

CREATE INDEX IF NOT EXISTS idx_stock_transfers_created_at 
ON stock_transfers(created_at DESC);

CREATE INDEX IF NOT EXISTS idx_stock_transactions_transfer 
ON stock_transactions(stock_transfer_id);

-- Step 4: Add comments for documentation
COMMENT ON TABLE stock_transfers IS 'Records stock transfers between branches';
COMMENT ON COLUMN stock_transfers.from_branch_product_id IS 'Source branch product ID';
COMMENT ON COLUMN stock_transfers.to_branch_product_id IS 'Destination branch product ID';
COMMENT ON COLUMN stock_transfers.catalog_product_id IS 'Catalog product ID (ensures same product)';
COMMENT ON COLUMN stock_transfers.quantity IS 'Quantity transferred';
COMMENT ON COLUMN stock_transfers.initiated_by IS 'User who initiated the transfer';
COMMENT ON COLUMN stock_transfers.status IS 'Transfer status: completed, pending, or cancelled';
COMMENT ON COLUMN stock_transactions.stock_transfer_id IS 'Links transaction to a stock transfer';


