# Store Keeper Portal

A Flask-based inventory management system for store keepers and inventory managers. This portal allows users to manage product catalogs, branch products, and initiate stock transfers between branches.

## Features

- **Product Catalog Management**: Add, edit, and manage products in the central catalog
- **Branch Product Management**: Manage product availability and pricing per branch
- **Stock Transfer System**: Transfer stock between branches with full transaction logging
- **Inventory Reporting**: Generate comprehensive inventory reports with filtering
- **User Authentication**: Secure login with role-based access control
- **Branch Access Control**: Users can be restricted to specific branches

## Installation

1. **Clone or download the project files**

2. **Install Python dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure Cloudinary for image uploads**:
   - Sign up for a free account at [Cloudinary](https://cloudinary.com)
   - Get your Cloud Name, API Key, and API Secret from the dashboard
   - Set environment variables:
     ```bash
     # On Windows (PowerShell)
     $env:CLOUDINARY_CLOUD_NAME="your-cloud-name"
     $env:CLOUDINARY_API_KEY="your-api-key"
     $env:CLOUDINARY_API_SECRET="your-api-secret"
     
     # On Linux/Mac
     export CLOUDINARY_CLOUD_NAME="your-cloud-name"
     export CLOUDINARY_API_KEY="your-api-key"
     export CLOUDINARY_API_SECRET="your-api-secret"
     ```
   - Or update the configuration directly in `main.py` (not recommended for production)

4. **Set up the database**:
   - Ensure PostgreSQL is running
   - Update the database URI in `main.py` if needed:
     ```python
     app.config['SQLALCHEMY_DATABASE_URI'] = 'postgresql://postgres:%23Deno0707@69.197.187.23:5432/abzone'
     ```

5. **Run the application**:
   ```bash
   python main.py
   ```

6. **Access the application**:
   - Open your browser and go to `http://localhost:5000`
   - Login with your store keeper credentials

## Database Schema

The application uses the existing database schema with the following key models:

- **ProductCatalog**: Central product catalog
- **BranchProduct**: Products available at specific branches
- **Branch**: Store locations
- **User**: System users with role-based access
- **StockTransaction**: Log of all stock movements
- **Category/SubCategory**: Product categorization

## User Roles

- **store_keeper**: Full access to inventory management
- **inventory_keeper**: Full access to inventory management  
- **admin**: Full system access

## Key Features

### Product Catalog Management
- Add new products to the central catalog
- Edit product information (name, code, category, image)
- Upload product images to Cloudinary with preview
- Search and filter products
- Categorize products by category and subcategory

### Branch Product Management
- Add products to specific branches
- Set buying and selling prices per branch
- Manage stock levels
- Control product visibility in customer apps
- Adjust stock quantities with transaction logging

### Stock Transfer System
- Transfer stock between branches
- Automatic creation of destination products if needed
- Full transaction logging
- Validation of available stock
- Notes and documentation for transfers

### Inventory Reporting
- Comprehensive inventory reports
- Filter by branch
- Export to CSV
- Print-friendly reports
- Stock status indicators (In Stock, Low Stock, Out of Stock)

## API Endpoints

- `GET /` - Dashboard
- `GET /login` - Login page
- `POST /login` - Process login
- `GET /logout` - Logout
- `GET /products` - Product catalog
- `GET /products/add` - Add product form
- `POST /products/add` - Create product
- `GET /products/edit/<id>` - Edit product form
- `POST /products/edit/<id>` - Update product
- `GET /branch-products` - Branch products
- `GET /branch-products/add` - Add branch product form
- `POST /branch-products/add` - Create branch product
- `GET /branch-products/edit/<id>` - Edit branch product form
- `POST /branch-products/edit/<id>` - Update branch product
- `GET /stock-transfers` - Stock transfers history
- `GET /stock-transfers/initiate` - Initiate transfer form
- `POST /stock-transfers/initiate` - Process transfer
- `GET /inventory-report` - Inventory report
- `GET /api/branch-products/<branch_id>` - API for branch products

## Security Features

- Password hashing using Werkzeug
- Session-based authentication
- Role-based access control
- Branch access restrictions
- CSRF protection (recommended to add)

## Configuration

Update the following in `main.py`:

```python
app.config['SECRET_KEY'] = 'your-secret-key-here'  # Change this!
app.config['SQLALCHEMY_DATABASE_URI'] = 'your-database-uri'
```

## Dependencies

- Flask 2.3.3
- Flask-SQLAlchemy 3.0.5
- Flask-Login 0.6.3
- Werkzeug 2.3.7
- psycopg2-binary 2.9.7
- python-dotenv 1.0.0
- cloudinary (for image uploads)

## Browser Support

- Modern browsers (Chrome, Firefox, Safari, Edge)
- Bootstrap 5.1.3 for responsive design
- Font Awesome 6.0.0 for icons

## Development

To run in development mode:

```bash
python main.py
```

The application will run on `http://localhost:5000` with debug mode enabled.

## Production Deployment

For production deployment:

1. Set `debug=False` in `main.py`
2. Use a production WSGI server like Gunicorn
3. Set up proper environment variables
4. Configure reverse proxy (nginx)
5. Use HTTPS
6. Set up proper logging

## Support

For issues or questions, please contact the development team.
