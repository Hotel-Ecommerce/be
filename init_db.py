"""
Database initialization script
Creates tables and optionally seeds initial data
"""
from app.core.database import init_db, SessionLocal
from app.models.user import User
from app.models.item import Item
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def create_initial_data():
    """Create some initial sample data"""
    db = SessionLocal()
    
    try:
        # Check if data already exists
        existing_users = db.query(User).count()
        if existing_users > 0:
            print("Database already contains data. Skipping initialization.")
            return
        
        # Create sample users
        print("Creating sample users...")
        users = [
            User(
                username="admin",
                email="admin@example.com",
                full_name="Admin User",
                hashed_password=pwd_context.hash("admin123"),
                is_active=True
            ),
            User(
                username="john_doe",
                email="john@example.com",
                full_name="John Doe",
                hashed_password=pwd_context.hash("password123"),
                is_active=True
            ),
            User(
                username="jane_smith",
                email="jane@example.com",
                full_name="Jane Smith",
                hashed_password=pwd_context.hash("password123"),
                is_active=True
            ),
        ]
        
        for user in users:
            db.add(user)
        
        # Create sample items
        print("Creating sample items...")
        items = [
            Item(
                name="Laptop",
                description="High-performance laptop for developers",
                price=1299.99,
                quantity=10,
                category="Electronics"
            ),
            Item(
                name="Wireless Mouse",
                description="Ergonomic wireless mouse",
                price=29.99,
                quantity=50,
                category="Electronics"
            ),
            Item(
                name="Mechanical Keyboard",
                description="RGB mechanical keyboard",
                price=89.99,
                quantity=30,
                category="Electronics"
            ),
            Item(
                name="USB-C Hub",
                description="7-in-1 USB-C hub",
                price=49.99,
                quantity=25,
                category="Accessories"
            ),
            Item(
                name="Webcam HD",
                description="1080p HD webcam",
                price=79.99,
                quantity=15,
                category="Electronics"
            ),
        ]
        
        for item in items:
            db.add(item)
        
        db.commit()
        print("✅ Initial data created successfully!")
        
    except Exception as e:
        print(f"❌ Error creating initial data: {e}")
        db.rollback()
    finally:
        db.close()


if __name__ == "__main__":
    print("Initializing database...")
    init_db()
    print("✅ Database tables created!")
    
    print("\nCreating initial sample data...")
    create_initial_data()
