#!/usr/bin/env python3
"""
Script to create a test user or fix existing users for the Store Keeper Portal
"""

from main import app, db
from models import User

def create_test_user():
    """Create a test user for the store keeper portal"""
    with app.app_context():
        # Check if test user already exists
        test_user = User.query.filter_by(email='storekeeper@test.com').first()
        
        if test_user:
            print(f"Test user already exists: {test_user.email}")
            print(f"Role: {test_user.role}")
            print(f"Password is hashed: {test_user.is_password_hashed()}")
            
            # Update role if needed
            if test_user.role not in ['store_keeper', 'inventory_keeper', 'admin', 'Store', 'store', 'STORE']:
                test_user.role = 'Store'
                db.session.commit()
                print("✓ Updated role to 'Store'")
            
            # Update password if not hashed
            if not test_user.is_password_hashed():
                test_user.set_password('password123')
                db.session.commit()
                print("✓ Updated password (now hashed)")
        else:
            # Create new test user
            test_user = User(
                email='storekeeper@test.com',
                firstname='Store',
                lastname='Keeper',
                role='Store',
                phone='1234567890'
            )
            test_user.set_password('password123')
            
            db.session.add(test_user)
            db.session.commit()
            print("✓ Created new test user")
        
        print("\nTest user credentials:")
        print("Email: storekeeper@test.com")
        print("Password: password123")
        print("Role: Store")

def list_all_users():
    """List all users in the database"""
    with app.app_context():
        users = User.query.all()
        print("\nAll users in database:")
        print("-" * 80)
        for user in users:
            print(f"ID: {user.id}")
            print(f"Email: {user.email}")
            print(f"Name: {user.firstname} {user.lastname}")
            print(f"Role: {user.role}")
            print(f"Password hashed: {user.is_password_hashed()}")
            print(f"Accessible branches: {user.accessible_branch_ids}")
            print("-" * 80)

def fix_user_role(user_email, new_role='Store'):
    """Fix a specific user's role"""
    with app.app_context():
        user = User.query.filter_by(email=user_email).first()
        if user:
            old_role = user.role
            user.role = new_role
            db.session.commit()
            print(f"✓ Updated {user.email} role from '{old_role}' to '{new_role}'")
        else:
            print(f"✗ User with email {user_email} not found")

if __name__ == '__main__':
    import sys
    
    if len(sys.argv) > 1:
        command = sys.argv[1]
        
        if command == 'list':
            list_all_users()
        elif command == 'fix' and len(sys.argv) > 2:
            email = sys.argv[2]
            role = sys.argv[3] if len(sys.argv) > 3 else 'store_keeper'
            fix_user_role(email, role)
        else:
            print("Usage:")
            print("  python create_test_user.py          # Create/fix test user")
            print("  python create_test_user.py list     # List all users")
            print("  python create_test_user.py fix <email> [role]  # Fix user role")
    else:
        create_test_user()
