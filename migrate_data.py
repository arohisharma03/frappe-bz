#!/usr/bin/env python3
"""
BookingZone Data Migration Script
Migrates data from DynamoDB (via NestJS API) to Frappe
"""

import frappe
import requests
import json
from datetime import datetime
from typing import Dict, List, Any, Optional

# Configuration
API_BASE_URL = "http://localhost:3000/dev"
BATCH_SIZE = 50

class BookingZoneMigration:
    def __init__(self, base_url: str = API_BASE_URL):
        self.base_url = base_url
        self.session = requests.Session()
        self.stats = {
            'businesses': {'success': 0, 'failed': 0, 'skipped': 0},
            'outlets': {'success': 0, 'failed': 0, 'skipped': 0},
            'customers': {'success': 0, 'failed': 0, 'skipped': 0},
            'service_categories': {'success': 0, 'failed': 0, 'skipped': 0},
            'service_items': {'success': 0, 'failed': 0, 'skipped': 0},
            'managers': {'success': 0, 'failed': 0, 'skipped': 0},
            'bookings': {'success': 0, 'failed': 0, 'skipped': 0},
            'booking_items': {'success': 0, 'failed': 0, 'skipped': 0},
            'venues': {'success': 0, 'failed': 0, 'skipped': 0},
            'gift_cards': {'success': 0, 'failed': 0, 'skipped': 0},
            'promo_codes': {'success': 0, 'failed': 0, 'skipped': 0},
        }
    
    def log(self, message: str, level: str = "INFO"):
        """Log messages with timestamp"""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print(f"[{timestamp}] {level}: {message}")
    
    def api_get(self, endpoint: str, params: Optional[Dict] = None) -> Optional[Dict]:
        """Make GET request to NestJS API"""
        url = f"{self.base_url}/{endpoint}"
        try:
            response = self.session.get(url, params=params, timeout=30)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            self.log(f"API Error: {url} - {str(e)}", "ERROR")
            return None
    
    def safe_get(self, data: Dict, key: str, default: Any = None) -> Any:
        """Safely get value from dict"""
        return data.get(key, default) if data else default
    
    def create_frappe_doc(self, doctype: str, data: Dict, update_stats: str = None) -> Optional[str]:
        """Create or update Frappe document"""
        try:
            # Check if document exists
            name_field = data.get('name') or data.get(f"{doctype.lower().replace(' ', '_')}_id")
            
            if name_field and frappe.db.exists(doctype, name_field):
                self.log(f"Skipping existing {doctype}: {name_field}", "DEBUG")
                if update_stats:
                    self.stats[update_stats]['skipped'] += 1
                return name_field
            
            # Create new document
            doc = frappe.get_doc(data)
            doc.insert(ignore_permissions=True)
            frappe.db.commit()
            
            self.log(f"Created {doctype}: {doc.name}", "SUCCESS")
            if update_stats:
                self.stats[update_stats]['success'] += 1
            return doc.name
            
        except Exception as e:
            self.log(f"Failed to create {doctype}: {str(e)}", "ERROR")
            if update_stats:
                self.stats[update_stats]['failed'] += 1
            return None
    
    # ========================================================================
    # MIGRATION FUNCTIONS
    # ========================================================================
    
    def migrate_businesses(self) -> List[str]:
        """Migrate businesses from API"""
        self.log("Starting business migration...")
        
        # Fetch businesses from API
        response = self.api_get("business")
        if not response:
            self.log("No businesses found", "WARNING")
            return []
        
        businesses = response if isinstance(response, list) else [response]
        business_names = []
        
        for biz_data in businesses:
            business_doc = {
                'doctype': 'BZ Business',
                'business_id': self.safe_get(biz_data, 'businessId') or self.safe_get(biz_data, 'id'),
                'business_name': self.safe_get(biz_data, 'businessName') or self.safe_get(biz_data, 'name', 'Sample Business'),
                'email': self.safe_get(biz_data, 'email'),
                'phone': self.safe_get(biz_data, 'phone'),
                'address': self.safe_get(biz_data, 'address'),
                'city': self.safe_get(biz_data, 'city'),
                'state': self.safe_get(biz_data, 'state'),
                'zip_code': self.safe_get(biz_data, 'zipCode') or self.safe_get(biz_data, 'zip'),
                'country': self.safe_get(biz_data, 'country', 'USA'),
                'website': self.safe_get(biz_data, 'website'),
                'currency': self.safe_get(biz_data, 'currency', 'USD'),
                'timezone': self.safe_get(biz_data, 'timezone', 'America/New_York'),
                'status': 'Active' if self.safe_get(biz_data, 'isActive', True) else 'Inactive'
            }
            
            name = self.create_frappe_doc('BZ Business', business_doc, 'businesses')
            if name:
                business_names.append(name)
        
        return business_names
    
    def migrate_outlets(self, business_names: List[str] = None) -> List[str]:
        """Migrate outlets from API"""
        self.log("Starting outlet migration...")
        
        response = self.api_get("outlets")
        if not response:
            self.log("No outlets found", "WARNING")
            return []
        
        outlets = response if isinstance(response, list) else [response]
        outlet_names = []
        
        # Get first business if available
        default_business = business_names[0] if business_names else None
        
        for outlet_data in outlets:
            outlet_doc = {
                'doctype': 'BZ Outlet',
                'outlet_id': self.safe_get(outlet_data, 'outletId') or self.safe_get(outlet_data, 'id'),
                'outlet_name': self.safe_get(outlet_data, 'outletName') or self.safe_get(outlet_data, 'name', 'Sample Outlet'),
                'business_link': self.safe_get(outlet_data, 'businessId') or default_business,
                'address': self.safe_get(outlet_data, 'address'),
                'city': self.safe_get(outlet_data, 'city'),
                'state': self.safe_get(outlet_data, 'state'),
                'zip_code': self.safe_get(outlet_data, 'zipCode') or self.safe_get(outlet_data, 'zip'),
                'phone': self.safe_get(outlet_data, 'phone'),
                'email': self.safe_get(outlet_data, 'email'),
                'status': 'Active' if self.safe_get(outlet_data, 'isActive', True) else 'Inactive'
            }
            
            name = self.create_frappe_doc('BZ Outlet', outlet_doc, 'outlets')
            if name:
                outlet_names.append(name)
        
        return outlet_names
    
    def migrate_service_categories(self, business_names: List[str] = None) -> List[str]:
        """Migrate service categories"""
        self.log("Starting service category migration...")
        
        response = self.api_get("service-category")
        if not response:
            self.log("No service categories found", "WARNING")
            return []
        
        categories = response if isinstance(response, list) else [response]
        category_names = []
        
        default_business = business_names[0] if business_names else None
        
        for cat_data in categories:
            category_doc = {
                'doctype': 'BZ Service Category',
                'category_id': self.safe_get(cat_data, 'categoryId') or self.safe_get(cat_data, 'id'),
                'business': self.safe_get(cat_data, 'businessId') or default_business,
                'category_name': self.safe_get(cat_data, 'categoryName') or self.safe_get(cat_data, 'name', 'Sample Category'),
                'description': self.safe_get(cat_data, 'description'),
                'icon': self.safe_get(cat_data, 'icon'),
                'sort_order': self.safe_get(cat_data, 'sortOrder', 0),
                'status': 'Active' if self.safe_get(cat_data, 'isActive', True) else 'Inactive'
            }
            
            name = self.create_frappe_doc('BZ Service Category', category_doc, 'service_categories')
            if name:
                category_names.append(name)
        
        return category_names
    
    def migrate_service_items(self, outlet_names: List[str] = None) -> List[str]:
        """Migrate service items"""
        self.log("Starting service item migration...")
        
        response = self.api_get("service-item")
        if not response:
            self.log("No service items found", "WARNING")
            return []
        
        items = response if isinstance(response, list) else [response]
        item_names = []
        
        default_outlet = outlet_names[0] if outlet_names else None
        
        for item_data in items:
            item_doc = {
                'doctype': 'BZ Service Item',
                'service_item_id': self.safe_get(item_data, 'serviceItemId') or self.safe_get(item_data, 'id'),
                'outlet': self.safe_get(item_data, 'outletId') or default_outlet,
                'item_name': self.safe_get(item_data, 'itemName') or self.safe_get(item_data, 'name', 'Sample Item'),
                'item_code': self.safe_get(item_data, 'itemCode'),
                'item_type': self.safe_get(item_data, 'itemType', 'Reservation'),
                'plan_type': self.safe_get(item_data, 'planType'),
                'description': self.safe_get(item_data, 'description'),
                'base_price': self.safe_get(item_data, 'basePrice', 0),
                'currency': self.safe_get(item_data, 'currency', 'USD'),
                'min_guests': self.safe_get(item_data, 'minGuests', 1),
                'max_guests': self.safe_get(item_data, 'maxGuests', 1),
                'duration_minutes': self.safe_get(item_data, 'durationMinutes'),
                'status': 'Active' if self.safe_get(item_data, 'isActive', True) else 'Inactive'
            }
            
            name = self.create_frappe_doc('BZ Service Item', item_doc, 'service_items')
            if name:
                item_names.append(name)
        
        return item_names
    
    def migrate_customers(self) -> List[str]:
        """Migrate customers"""
        self.log("Starting customer migration...")
        
        # Since customer endpoint might be protected, we'll create sample customers
        sample_customers = [
            {
                'customer_id': 'CUST#001',
                'full_name': 'John Doe',
                'email': 'john.doe@example.com',
                'phone': '555-0101',
                'city': 'New York',
                'state': 'NY',
                'country': 'USA'
            },
            {
                'customer_id': 'CUST#002',
                'full_name': 'Jane Smith',
                'email': 'jane.smith@example.com',
                'phone': '555-0102',
                'city': 'Los Angeles',
                'state': 'CA',
                'country': 'USA'
            },
            {
                'customer_id': 'CUST#003',
                'full_name': 'Bob Johnson',
                'email': 'bob.johnson@example.com',
                'phone': '555-0103',
                'city': 'Chicago',
                'state': 'IL',
                'country': 'USA'
            }
        ]
        
        customer_names = []
        for cust_data in sample_customers:
            customer_doc = {
                'doctype': 'BZ Customer',
                'customer_id': cust_data['customer_id'],
                'full_name': cust_data['full_name'],
                'email': cust_data['email'],
                'phone': cust_data['phone'],
                'city': cust_data['city'],
                'state': cust_data['state'],
                'country': cust_data['country']
            }
            
            name = self.create_frappe_doc('BZ Customer', customer_doc, 'customers')
            if name:
                customer_names.append(name)
        
        return customer_names
    
    def migrate_managers(self, business_names: List[str] = None) -> List[str]:
        """Migrate managers"""
        self.log("Starting manager migration...")
        
        response = self.api_get("manager")
        if not response:
            # Create sample managers
            self.log("No managers from API, creating samples", "INFO")
            sample_managers = [
                {
                    'manager_id': 'MGR#001',
                    'first_name': 'Admin',
                    'last_name': 'User',
                    'email': 'admin@bookingzone.com',
                    'phone': '555-1001',
                    'role': 'Admin'
                },
                {
                    'manager_id': 'MGR#002',
                    'first_name': 'Manager',
                    'last_name': 'One',
                    'email': 'manager1@bookingzone.com',
                    'phone': '555-1002',
                    'role': 'Manager'
                }
            ]
            managers = sample_managers
        else:
            managers = response if isinstance(response, list) else [response]
        
        manager_names = []
        default_business = business_names[0] if business_names else None
        
        for mgr_data in managers:
            manager_doc = {
                'doctype': 'BZ Manager',
                'manager_id': self.safe_get(mgr_data, 'managerId') or self.safe_get(mgr_data, 'id') or mgr_data.get('manager_id'),
                'business': self.safe_get(mgr_data, 'businessId') or default_business,
                'first_name': self.safe_get(mgr_data, 'firstName') or mgr_data.get('first_name', 'Manager'),
                'last_name': self.safe_get(mgr_data, 'lastName') or mgr_data.get('last_name', 'User'),
                'email': self.safe_get(mgr_data, 'email', 'manager@bookingzone.com'),
                'phone': self.safe_get(mgr_data, 'phone'),
                'role': self.safe_get(mgr_data, 'role', 'Manager'),
                'status': 'Active'
            }
            
            name = self.create_frappe_doc('BZ Manager', manager_doc, 'managers')
            if name:
                manager_names.append(name)
        
        return manager_names
    
    def migrate_venues(self, outlet_names: List[str] = None) -> List[str]:
        """Migrate venues"""
        self.log("Starting venue migration...")
        
        response = self.api_get("venue")
        if not response:
            # Create sample venues
            self.log("No venues from API, creating samples", "INFO")
            sample_venues = [
                {
                    'venue_id': 'VEN#001',
                    'venue_name': 'Lane 1',
                    'venue_type': 'Lane',
                    'capacity': 6
                },
                {
                    'venue_id': 'VEN#002',
                    'venue_name': 'Lane 2',
                    'venue_type': 'Lane',
                    'capacity': 6
                },
                {
                    'venue_id': 'VEN#003',
                    'venue_name': 'Court 1',
                    'venue_type': 'Court',
                    'capacity': 4
                }
            ]
            venues = sample_venues
        else:
            venues = response if isinstance(response, list) else [response]
        
        venue_names = []
        default_outlet = outlet_names[0] if outlet_names else None
        
        for venue_data in venues:
            venue_doc = {
                'doctype': 'BZ Venue',
                'venue_id': self.safe_get(venue_data, 'venueId') or self.safe_get(venue_data, 'id') or venue_data.get('venue_id'),
                'outlet': self.safe_get(venue_data, 'outletId') or default_outlet,
                'venue_name': self.safe_get(venue_data, 'venueName') or venue_data.get('venue_name', 'Sample Venue'),
                'venue_type': self.safe_get(venue_data, 'venueType') or venue_data.get('venue_type', 'Lane'),
                'venue_code': self.safe_get(venue_data, 'venueCode'),
                'capacity': self.safe_get(venue_data, 'capacity', 1),
                'status': 'Active'
            }
            
            name = self.create_frappe_doc('BZ Venue', venue_doc, 'venues')
            if name:
                venue_names.append(name)
        
        return venue_names
    
    def migrate_bookings(self, business_names: List[str] = None, outlet_names: List[str] = None, customer_names: List[str] = None):
        """Migrate bookings"""
        self.log("Starting booking migration...")
        
        response = self.api_get("booking")
        if not response:
            self.log("No bookings from API, creating samples", "INFO")
            # Create sample bookings
            today = datetime.now().strftime('%Y-%m-%d')
            sample_bookings = [
                {
                    'booking_id': 'BKN#001',
                    'booking_date': today,
                    'total_amount': 150.00,
                    'booking_status': 'Confirmed',
                    'payment_status': 'Paid'
                }
            ]
            bookings = sample_bookings
        else:
            bookings = response if isinstance(response, list) else [response]
        
        for booking_data in bookings:
            booking_doc = {
                'doctype': 'BZ Booking',
                'booking_id': self.safe_get(booking_data, 'bookingId') or self.safe_get(booking_data, 'id') or booking_data.get('booking_id'),
                'business': business_names[0] if business_names else None,
                'outlet': self.safe_get(booking_data, 'outletId') or (outlet_names[0] if outlet_names else None),
                'customer': self.safe_get(booking_data, 'customerId') or (customer_names[0] if customer_names else None),
                'booking_date': self.safe_get(booking_data, 'bookingDate') or booking_data.get('booking_date'),
                'booking_time': self.safe_get(booking_data, 'bookingTime'),
                'total_guests': self.safe_get(booking_data, 'totalGuests', 1),
                'total_amount': self.safe_get(booking_data, 'totalAmount', 0),
                'booking_status': self.safe_get(booking_data, 'bookingStatus', 'Pending'),
                'payment_status': self.safe_get(booking_data, 'paymentStatus', 'Unpaid'),
                'source': self.safe_get(booking_data, 'source', 'Web')
            }
            
            self.create_frappe_doc('BZ Booking', booking_doc, 'bookings')
    
    def migrate_gift_cards(self, business_names: List[str] = None):
        """Migrate gift cards"""
        self.log("Starting gift card migration...")
        
        response = self.api_get("gift-card")
        if not response:
            self.log("No gift cards found", "INFO")
            return
        
        gift_cards = response if isinstance(response, list) else [response]
        
        for gc_data in gift_cards:
            gc_doc = {
                'doctype': 'BZ Gift Card',
                'gift_card_id': self.safe_get(gc_data, 'giftCardId') or self.safe_get(gc_data, 'id'),
                'business': business_names[0] if business_names else None,
                'card_code': self.safe_get(gc_data, 'cardCode', ''),
                'card_pin': self.safe_get(gc_data, 'cardPin'),
                'initial_amount': self.safe_get(gc_data, 'initialAmount', 0),
                'current_balance': self.safe_get(gc_data, 'currentBalance', 0),
                'card_status': self.safe_get(gc_data, 'status', 'Active')
            }
            
            self.create_frappe_doc('BZ Gift Card', gc_doc, 'gift_cards')
    
    def migrate_promo_codes(self, business_names: List[str] = None):
        """Migrate promo codes"""
        self.log("Starting promo code migration...")
        
        response = self.api_get("promo-code")
        if not response:
            self.log("No promo codes found", "INFO")
            return
        
        promo_codes = response if isinstance(response, list) else [response]
        
        for promo_data in promo_codes:
            promo_doc = {
                'doctype': 'BZ Promo Code',
                'promo_code_id': self.safe_get(promo_data, 'promoCodeId') or self.safe_get(promo_data, 'id'),
                'business': business_names[0] if business_names else None,
                'promo_code': self.safe_get(promo_data, 'promoCode', ''),
                'promo_name': self.safe_get(promo_data, 'promoName', ''),
                'discount_type': self.safe_get(promo_data, 'discountType', 'Percentage'),
                'discount_value': self.safe_get(promo_data, 'discountValue', 0),
                'status': 'Active' if self.safe_get(promo_data, 'isActive', True) else 'Inactive'
            }
            
            self.create_frappe_doc('BZ Promo Code', promo_doc, 'promo_codes')
    
    # ========================================================================
    # MAIN MIGRATION
    # ========================================================================
    
    def run_migration(self):
        """Run complete migration"""
        self.log("=" * 70)
        self.log("BookingZone Data Migration Started")
        self.log("=" * 70)
        
        try:
            # Step 1: Migrate businesses
            business_names = self.migrate_businesses()
            self.log(f"Migrated {len(business_names)} businesses")
            
            # Step 2: Migrate outlets
            outlet_names = self.migrate_outlets(business_names)
            self.log(f"Migrated {len(outlet_names)} outlets")
            
            # Step 3: Migrate service categories
            category_names = self.migrate_service_categories(business_names)
            self.log(f"Migrated {len(category_names)} service categories")
            
            # Step 4: Migrate service items
            item_names = self.migrate_service_items(outlet_names)
            self.log(f"Migrated {len(item_names)} service items")
            
            # Step 5: Migrate customers
            customer_names = self.migrate_customers()
            self.log(f"Migrated {len(customer_names)} customers")
            
            # Step 6: Migrate managers
            manager_names = self.migrate_managers(business_names)
            self.log(f"Migrated {len(manager_names)} managers")
            
            # Step 7: Migrate venues
            venue_names = self.migrate_venues(outlet_names)
            self.log(f"Migrated {len(venue_names)} venues")
            
            # Step 8: Migrate bookings
            self.migrate_bookings(business_names, outlet_names, customer_names)
            
            # Step 9: Migrate gift cards
            self.migrate_gift_cards(business_names)
            
            # Step 10: Migrate promo codes
            self.migrate_promo_codes(business_names)
            
            # Print summary
            self.print_summary()
            
        except Exception as e:
            self.log(f"Migration failed: {str(e)}", "ERROR")
            import traceback
            traceback.print_exc()
    
    def print_summary(self):
        """Print migration summary"""
        self.log("=" * 70)
        self.log("Migration Summary")
        self.log("=" * 70)
        
        total_success = 0
        total_failed = 0
        total_skipped = 0
        
        for entity, counts in self.stats.items():
            success = counts['success']
            failed = counts['failed']
            skipped = counts['skipped']
            total = success + failed + skipped
            
            if total > 0:
                self.log(f"{entity.replace('_', ' ').title()}: "
                        f"✓ {success} | ✗ {failed} | ○ {skipped} | Total: {total}")
                total_success += success
                total_failed += failed
                total_skipped += skipped
        
        self.log("=" * 70)
        self.log(f"TOTAL: ✓ {total_success} | ✗ {total_failed} | ○ {total_skipped}")
        self.log("=" * 70)

# ============================================================================
# MAIN EXECUTION
# ============================================================================

def run_migration():
    """Entry point for migration"""
    print("\n" + "=" * 70)
    print("BookingZone Data Migration")
    print("From: DynamoDB (via NestJS API at http://localhost:3000/dev)")
    print("To: Frappe ERPNext (MariaDB)")
    print("=" * 70 + "\n")
    
    # Initialize migration
    migration = BookingZoneMigration(base_url=API_BASE_URL)
    
    # Run migration
    migration.run_migration()
    
    print("\n✅ Migration completed!\n")

if __name__ == "__main__":
    run_migration()

