#!/usr/bin/env python3
"""
Store Keeper Portal - Startup Script
Run this script to start the Flask application
"""

import os
import sys
from main import app, db

if __name__ == '__main__':
    # Create database tables if they don't exist
    with app.app_context():
        try:
            db.create_all()
            print("✓ Database tables created/verified successfully")
        except Exception as e:
            print(f"✗ Error creating database tables: {e}")
            sys.exit(1)
    
    # Start the Flask application
    print("🚀 Starting Store Keeper Portal...")
    print("📱 Access the application at: http://localhost:5000")
    print("🔐 Login with your store keeper credentials")
    print("⏹️  Press Ctrl+C to stop the server")
    print("-" * 50)
    
    try:
        app.run(debug=True, host='0.0.0.0', port=5000)
    except KeyboardInterrupt:
        print("\n👋 Server stopped by user")
    except Exception as e:
        print(f"✗ Error starting server: {e}")
        sys.exit(1)
