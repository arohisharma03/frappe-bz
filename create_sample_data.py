#!/usr/bin/env python3
"""
BookingZone Sample Data Creation
Creates comprehensive sample data for testing
"""

import frappe
from datetime import datetime, timedelta
import random

def log(message):
    print(f"  {message}")

def create_sample_data():
    """Create comprehensive sample data"""
    print("\n" + "="*70)
    print("BookingZone Sample Data Creation")
    print("="*70 + "\n")
    
    stats = {'created': 0, 'skipped': 0, 'failed': 0}
    
    # ========================================================================
    # 1. CREATE BUSINESSES
    # ========================================================================
    print("1. Creating Businesses...")
    
    businesses = [
        {
            'doctype': 'BZ Business',
            'business_id': 'BUS#001',
            'business_name': 'Strike & Spare Bowling Center',
            'email': 'info@strikespare.com',
            'phone': '555-0101',
            'address': '123 Main Street',
            'city': 'New York',
            'state': 'NY',
            'zip_code': '10001',
            'country': 'United States',
            'website': 'https://strikespare.com',
            'currency': 'USD',
            'timezone': 'America/New_York',
            'status': 'Active'
        },
        {
            'doctype': 'BZ Business',
            'business_id': 'BUS#002',
            'business_name': 'Sunset Lanes Entertainment',
            'email': 'contact@sunsetlanes.com',
            'phone': '555-0102',
            'address': '456 West Avenue',
            'city': 'Los Angeles',
            'state': 'CA',
            'zip_code': '90001',
            'country': 'United States',
            'website': 'https://sunsetlanes.com',
            'currency': 'USD',
            'timezone': 'America/Los_Angeles',
            'status': 'Active'
        }
    ]
    
    business_names = []
    for biz in businesses:
        try:
            if not frappe.db.exists('BZ Business', biz['business_name']):
                doc = frappe.get_doc(biz)
                doc.insert(ignore_permissions=True)
                frappe.db.commit()
                business_names.append(doc.name)
                log(f"✓ Created business: {doc.name}")
                stats['created'] += 1
            else:
                business_names.append(biz['business_name'])
                log(f"○ Skipped existing: {biz['business_name']}")
                stats['skipped'] += 1
        except Exception as e:
            log(f"✗ Failed: {str(e)}")
            stats['failed'] += 1
    
    # ========================================================================
    # 2. CREATE OUTLETS
    # ========================================================================
    print("\n2. Creating Outlets...")
    
    outlets = [
        {
            'doctype': 'BZ Outlet',
            'outlet_id': 'OUT#001',
            'outlet_name': 'Strike & Spare - Manhattan',
            'business_link': 'BUS#001',
            'address': '123 Main Street',
            'city': 'New York',
            'state': 'NY',
            'zip_code': '10001',
            'phone': '555-0111',
            'email': 'manhattan@strikespare.com',
            'status': 'Active'
        },
        {
            'doctype': 'BZ Outlet',
            'outlet_id': 'OUT#002',
            'outlet_name': 'Strike & Spare - Brooklyn',
            'business_link': 'BUS#001',
            'address': '789 Brooklyn Ave',
            'city': 'Brooklyn',
            'state': 'NY',
            'zip_code': '11201',
            'phone': '555-0112',
            'email': 'brooklyn@strikespare.com',
            'status': 'Active'
        },
        {
            'doctype': 'BZ Outlet',
            'outlet_id': 'OUT#003',
            'outlet_name': 'Sunset Lanes - Hollywood',
            'business_link': 'BUS#002',
            'address': '456 West Avenue',
            'city': 'Los Angeles',
            'state': 'CA',
            'zip_code': '90001',
            'phone': '555-0201',
            'email': 'hollywood@sunsetlanes.com',
            'status': 'Active'
        }
    ]
    
    outlet_names = []
    for outlet in outlets:
        try:
            if not frappe.db.exists('BZ Outlet', outlet['outlet_name']):
                doc = frappe.get_doc(outlet)
                doc.insert(ignore_permissions=True)
                frappe.db.commit()
                outlet_names.append(doc.name)
                log(f"✓ Created outlet: {doc.name}")
                stats['created'] += 1
            else:
                outlet_names.append(outlet['outlet_name'])
                log(f"○ Skipped existing: {outlet['outlet_name']}")
                stats['skipped'] += 1
        except Exception as e:
            log(f"✗ Failed: {str(e)}")
            stats['failed'] += 1
    
    # ========================================================================
    # 3. CREATE SERVICE CATEGORIES
    # ========================================================================
    print("\n3. Creating Service Categories...")
    
    categories = [
        {
            'doctype': 'BZ Service Category',
            'category_id': 'CAT#001',
            'business': 'BUS#001',
            'category_name': 'Bowling',
            'description': 'Bowling lane rentals',
            'icon': 'bowling-ball',
            'sort_order': 1,
            'status': 'Active'
        },
        {
            'doctype': 'BZ Service Category',
            'category_id': 'CAT#002',
            'business': 'BUS#001',
            'category_name': 'Events & Parties',
            'description': 'Party packages and events',
            'icon': 'party',
            'sort_order': 2,
            'status': 'Active'
        },
        {
            'doctype': 'BZ Service Category',
            'category_id': 'CAT#003',
            'business': 'BUS#001',
            'category_name': 'Food & Beverage',
            'description': 'Food and drink add-ons',
            'icon': 'utensils',
            'sort_order': 3,
            'status': 'Active'
        }
    ]
    
    category_names = []
    for cat in categories:
        try:
            if not frappe.db.exists('BZ Service Category', cat['category_id']):
                doc = frappe.get_doc(cat)
                doc.insert(ignore_permissions=True)
                frappe.db.commit()
                category_names.append(doc.name)
                log(f"✓ Created category: {doc.name}")
                stats['created'] += 1
            else:
                category_names.append(cat['category_id'])
                log(f"○ Skipped existing: {cat['category_id']}")
                stats['skipped'] += 1
        except Exception as e:
            log(f"✗ Failed: {str(e)}")
            stats['failed'] += 1
    
    # ========================================================================
    # 4. CREATE SERVICE ITEMS
    # ========================================================================
    print("\n4. Creating Service Items...")
    
    service_items = [
        {
            'doctype': 'BZ Service Item',
            'service_item_id': 'ITEM#001',
            'business': 'BUS#001',
            'outlet': 'OUT#001',
            'service_category': 'CAT#001',
            'item_name': 'Standard Lane (1 Hour)',
            'item_code': 'LANE-STD-1H',
            'item_type': 'Reservation',
            'plan_type': 'PerSlot',
            'description': 'Standard bowling lane rental for 1 hour, includes shoes for up to 6 people',
            'base_price': 50.00,
            'currency': 'USD',
            'min_guests': 1,
            'max_guests': 6,
            'duration_minutes': 60,
            'buffer_minutes': 15,
            'is_online_booking_enabled': 1,
            'is_walk_in_enabled': 1,
            'status': 'Active'
        },
        {
            'doctype': 'BZ Service Item',
            'service_item_id': 'ITEM#002',
            'business': business_names[0] if business_names else None,
            'outlet': outlet_names[0] if outlet_names else None,
            'service_category': category_names[0] if category_names else None,
            'item_name': 'Premium Lane (2 Hours)',
            'item_code': 'LANE-PREM-2H',
            'item_type': 'Reservation',
            'plan_type': 'PerSlot',
            'description': 'Premium bowling lane rental for 2 hours with VIP seating',
            'base_price': 90.00,
            'currency': 'USD',
            'min_guests': 1,
            'max_guests': 8,
            'duration_minutes': 120,
            'buffer_minutes': 15,
            'is_online_booking_enabled': 1,
            'is_walk_in_enabled': 1,
            'status': 'Active'
        },
        {
            'doctype': 'BZ Service Item',
            'service_item_id': 'ITEM#003',
            'business': business_names[0] if business_names else None,
            'outlet': outlet_names[0] if outlet_names else None,
            'service_category': category_names[1] if len(category_names) > 1 else None,
            'item_name': 'Birthday Party Package',
            'item_code': 'PARTY-BDAY',
            'item_type': 'PartyEvent',
            'plan_type': 'PerBooking',
            'description': 'Complete birthday party package including 2 lanes, food, and decorations',
            'base_price': 350.00,
            'currency': 'USD',
            'min_guests': 8,
            'max_guests': 20,
            'duration_minutes': 180,
            'require_deposit': 1,
            'deposit_amount': 100.00,
            'deposit_type': 'Fixed',
            'status': 'Active'
        },
        {
            'doctype': 'BZ Service Item',
            'service_item_id': 'ITEM#004',
            'business': business_names[0] if business_names else None,
            'outlet': outlet_names[0] if outlet_names else None,
            'service_category': category_names[2] if len(category_names) > 2 else None,
            'item_name': 'Pizza & Drinks Combo',
            'item_code': 'FOOD-PIZZA-COMBO',
            'item_type': 'Addon',
            'plan_type': 'PerPerson',
            'description': 'Large pizza and soft drinks for the group',
            'base_price': 15.00,
            'currency': 'USD',
            'min_guests': 1,
            'max_guests': 1,
            'status': 'Active'
        }
    ]
    
    service_item_names = []
    for item in service_items:
        try:
            if not frappe.db.exists('BZ Service Item', item['item_name']):
                doc = frappe.get_doc(item)
                doc.insert(ignore_permissions=True)
                frappe.db.commit()
                service_item_names.append(doc.name)
                log(f"✓ Created service item: {doc.name}")
                stats['created'] += 1
            else:
                service_item_names.append(item['item_name'])
                log(f"○ Skipped existing: {item['item_name']}")
                stats['skipped'] += 1
        except Exception as e:
            log(f"✗ Failed: {str(e)}")
            stats['failed'] += 1
    
    # ========================================================================
    # 5. CREATE VENUES
    # ========================================================================
    print("\n5. Creating Venues...")
    
    venues = [
        {
            'doctype': 'BZ Venue',
            'venue_id': 'VEN#001',
            'outlet': outlet_names[0] if outlet_names else None,
            'venue_name': 'Lane 1',
            'venue_type': 'Lane',
            'venue_code': 'L1',
            'capacity': 6,
            'status': 'Active'
        },
        {
            'doctype': 'BZ Venue',
            'venue_id': 'VEN#002',
            'outlet': outlet_names[0] if outlet_names else None,
            'venue_name': 'Lane 2',
            'venue_type': 'Lane',
            'venue_code': 'L2',
            'capacity': 6,
            'status': 'Active'
        },
        {
            'doctype': 'BZ Venue',
            'venue_id': 'VEN#003',
            'outlet': outlet_names[0] if outlet_names else None,
            'venue_name': 'Lane 3 (VIP)',
            'venue_type': 'Lane',
            'venue_code': 'L3-VIP',
            'capacity': 8,
            'status': 'Active'
        },
        {
            'doctype': 'BZ Venue',
            'venue_id': 'VEN#004',
            'outlet': outlet_names[0] if outlet_names else None,
            'venue_name': 'Party Room A',
            'venue_type': 'Room',
            'venue_code': 'PRA',
            'capacity': 20,
            'status': 'Active'
        }
    ]
    
    venue_names = []
    for venue in venues:
        try:
            if not frappe.db.exists('BZ Venue', venue['venue_name']):
                doc = frappe.get_doc(venue)
                doc.insert(ignore_permissions=True)
                frappe.db.commit()
                venue_names.append(doc.name)
                log(f"✓ Created venue: {doc.name}")
                stats['created'] += 1
            else:
                venue_names.append(venue['venue_name'])
                log(f"○ Skipped existing: {venue['venue_name']}")
                stats['skipped'] += 1
        except Exception as e:
            log(f"✗ Failed: {str(e)}")
            stats['failed'] += 1
    
    # ========================================================================
    # 6. CREATE CUSTOMERS
    # ========================================================================
    print("\n6. Creating Customers...")
    
    customers = [
        {
            'doctype': 'BZ Customer',
            'customer_id': 'CUST#001',
            'full_name': 'John Doe',
            'email': 'john.doe@example.com',
            'phone': '555-1001',
            'address': '100 Customer Street',
            'city': 'New York',
            'state': 'NY',
            'zip_code': '10002',
            'country': 'United States'
        },
        {
            'doctype': 'BZ Customer',
            'customer_id': 'CUST#002',
            'full_name': 'Jane Smith',
            'email': 'jane.smith@example.com',
            'phone': '555-1002',
            'address': '200 Customer Avenue',
            'city': 'Brooklyn',
            'state': 'NY',
            'zip_code': '11202',
            'country': 'United States'
        },
        {
            'doctype': 'BZ Customer',
            'customer_id': 'CUST#003',
            'full_name': 'Bob Johnson',
            'email': 'bob.johnson@example.com',
            'phone': '555-1003',
            'address': '300 Client Road',
            'city': 'Queens',
            'state': 'NY',
            'zip_code': '11355',
            'country': 'United States'
        }
    ]
    
    customer_names = []
    for cust in customers:
        try:
            if not frappe.db.exists('BZ Customer', cust['full_name']):
                doc = frappe.get_doc(cust)
                doc.insert(ignore_permissions=True)
                frappe.db.commit()
                customer_names.append(doc.name)
                log(f"✓ Created customer: {doc.name}")
                stats['created'] += 1
            else:
                customer_names.append(cust['full_name'])
                log(f"○ Skipped existing: {cust['full_name']}")
                stats['skipped'] += 1
        except Exception as e:
            log(f"✗ Failed: {str(e)}")
            stats['failed'] += 1
    
    # ========================================================================
    # 7. CREATE MANAGERS
    # ========================================================================
    print("\n7. Creating Managers...")
    
    managers = [
        {
            'doctype': 'BZ Manager',
            'manager_id': 'MGR#001',
            'business': business_names[0] if business_names else None,
            'first_name': 'Alice',
            'last_name': 'Manager',
            'email': 'alice.manager@strikespare.com',
            'phone': '555-2001',
            'role': 'Admin',
            'status': 'Active'
        },
        {
            'doctype': 'BZ Manager',
            'manager_id': 'MGR#002',
            'business': business_names[0] if business_names else None,
            'first_name': 'Bob',
            'last_name': 'Supervisor',
            'email': 'bob.supervisor@strikespare.com',
            'phone': '555-2002',
            'role': 'Manager',
            'status': 'Active'
        }
    ]
    
    manager_names = []
    for mgr in managers:
        try:
            full_name = f"{mgr['first_name']} {mgr['last_name']}"
            if not frappe.db.exists('BZ Manager', full_name):
                doc = frappe.get_doc(mgr)
                doc.insert(ignore_permissions=True)
                frappe.db.commit()
                manager_names.append(doc.name)
                log(f"✓ Created manager: {doc.name}")
                stats['created'] += 1
            else:
                manager_names.append(full_name)
                log(f"○ Skipped existing: {full_name}")
                stats['skipped'] += 1
        except Exception as e:
            log(f"✗ Failed: {str(e)}")
            stats['failed'] += 1
    
    # ========================================================================
    # 8. CREATE BOOKINGS
    # ========================================================================
    print("\n8. Creating Bookings...")
    
    today = datetime.now().date()
    
    bookings = [
        {
            'doctype': 'BZ Booking',
            'booking_id': 'BKN#001',
            'business': business_names[0] if business_names else None,
            'outlet': outlet_names[0] if outlet_names else None,
            'customer': customer_names[0] if customer_names else None,
            'booking_date': today,
            'booking_time': '18:00:00',
            'total_guests': 4,
            'subtotal': 50.00,
            'tax_amount': 4.00,
            'total_amount': 54.00,
            'paid_amount': 54.00,
            'booking_status': 'Confirmed',
            'payment_status': 'Paid',
            'source': 'Web'
        },
        {
            'doctype': 'BZ Booking',
            'booking_id': 'BKN#002',
            'business': business_names[0] if business_names else None,
            'outlet': outlet_names[0] if outlet_names else None,
            'customer': customer_names[1] if len(customer_names) > 1 else customer_names[0],
            'booking_date': today + timedelta(days=1),
            'booking_time': '19:00:00',
            'total_guests': 6,
            'subtotal': 90.00,
            'tax_amount': 7.20,
            'total_amount': 97.20,
            'paid_amount': 0,
            'booking_status': 'Confirmed',
            'payment_status': 'Unpaid',
            'source': 'Mobile'
        },
        {
            'doctype': 'BZ Booking',
            'booking_id': 'BKN#003',
            'business': business_names[0] if business_names else None,
            'outlet': outlet_names[0] if outlet_names else None,
            'customer': customer_names[2] if len(customer_names) > 2 else customer_names[0],
            'booking_date': today + timedelta(days=7),
            'booking_time': '14:00:00',
            'total_guests': 15,
            'subtotal': 350.00,
            'tax_amount': 28.00,
            'total_amount': 378.00,
            'paid_amount': 100.00,
            'booking_status': 'Confirmed',
            'payment_status': 'Partial',
            'source': 'Phone'
        }
    ]
    
    booking_names = []
    for booking in bookings:
        try:
            if not frappe.db.exists('BZ Booking', booking['booking_id']):
                doc = frappe.get_doc(booking)
                doc.insert(ignore_permissions=True)
                frappe.db.commit()
                booking_names.append(doc.name)
                log(f"✓ Created booking: {doc.name}")
                stats['created'] += 1
            else:
                booking_names.append(booking['booking_id'])
                log(f"○ Skipped existing: {booking['booking_id']}")
                stats['skipped'] += 1
        except Exception as e:
            log(f"✗ Failed: {str(e)}")
            stats['failed'] += 1
    
    # ========================================================================
    # 9. CREATE BOOKING ITEMS
    # ========================================================================
    print("\n9. Creating Booking Items...")
    
    booking_items = [
        {
            'doctype': 'BZ Booking Item',
            'booking_item_id': 'BKITM#001',
            'booking': booking_names[0] if booking_names else None,
            'service_item': service_item_names[0] if service_item_names else None,
            'item_name': 'Standard Lane (1 Hour)',
            'item_type': 'Reservation',
            'plan_type': 'PerSlot',
            'booking_date': today,
            'start_time': '18:00:00',
            'end_time': '19:00:00',
            'duration_minutes': 60,
            'unit_price': 50.00,
            'quantity': 1,
            'total_amount': 50.00,
            'total_guests': 4,
            'item_status': 'Active'
        },
        {
            'doctype': 'BZ Booking Item',
            'booking_item_id': 'BKITM#002',
            'booking': booking_names[1] if len(booking_names) > 1 else None,
            'service_item': service_item_names[1] if len(service_item_names) > 1 else None,
            'item_name': 'Premium Lane (2 Hours)',
            'item_type': 'Reservation',
            'plan_type': 'PerSlot',
            'booking_date': today + timedelta(days=1),
            'start_time': '19:00:00',
            'end_time': '21:00:00',
            'duration_minutes': 120,
            'unit_price': 90.00,
            'quantity': 1,
            'total_amount': 90.00,
            'total_guests': 6,
            'item_status': 'Active'
        }
    ]
    
    for item in booking_items:
        try:
            if not frappe.db.exists('BZ Booking Item', item['booking_item_id']):
                doc = frappe.get_doc(item)
                doc.insert(ignore_permissions=True)
                frappe.db.commit()
                log(f"✓ Created booking item: {doc.name}")
                stats['created'] += 1
            else:
                log(f"○ Skipped existing: {item['booking_item_id']}")
                stats['skipped'] += 1
        except Exception as e:
            log(f"✗ Failed: {str(e)}")
            stats['failed'] += 1
    
    # ========================================================================
    # 10. CREATE GIFT CARDS
    # ========================================================================
    print("\n10. Creating Gift Cards...")
    
    gift_cards = [
        {
            'doctype': 'BZ Gift Card',
            'gift_card_id': 'GC#001',
            'business': business_names[0] if business_names else None,
            'card_code': 'GC-2024-001',
            'card_pin': '1234',
            'initial_amount': 100.00,
            'current_balance': 100.00,
            'recipient_name': 'Sarah Williams',
            'recipient_email': 'sarah.w@example.com',
            'card_status': 'Active'
        },
        {
            'doctype': 'BZ Gift Card',
            'gift_card_id': 'GC#002',
            'business': business_names[0] if business_names else None,
            'card_code': 'GC-2024-002',
            'card_pin': '5678',
            'initial_amount': 50.00,
            'current_balance': 25.00,
            'recipient_name': 'Mike Brown',
            'recipient_email': 'mike.b@example.com',
            'card_status': 'Active'
        }
    ]
    
    for gc in gift_cards:
        try:
            if not frappe.db.exists('BZ Gift Card', gc['card_code']):
                doc = frappe.get_doc(gc)
                doc.insert(ignore_permissions=True)
                frappe.db.commit()
                log(f"✓ Created gift card: {doc.name}")
                stats['created'] += 1
            else:
                log(f"○ Skipped existing: {gc['card_code']}")
                stats['skipped'] += 1
        except Exception as e:
            log(f"✗ Failed: {str(e)}")
            stats['failed'] += 1
    
    # ========================================================================
    # 11. CREATE PROMO CODES
    # ========================================================================
    print("\n11. Creating Promo Codes...")
    
    promo_codes = [
        {
            'doctype': 'BZ Promo Code',
            'promo_code_id': 'PROMO#001',
            'business': business_names[0] if business_names else None,
            'promo_code': 'WELCOME10',
            'promo_name': 'Welcome 10% Off',
            'description': 'Get 10% off your first booking',
            'discount_type': 'Percentage',
            'discount_value': 10.0,
            'max_total_uses': 100,
            'max_uses_per_customer': 1,
            'current_uses': 5,
            'valid_from': today,
            'valid_to': today + timedelta(days=90),
            'status': 'Active'
        },
        {
            'doctype': 'BZ Promo Code',
            'promo_code_id': 'PROMO#002',
            'business': business_names[0] if business_names else None,
            'promo_code': 'SAVE20',
            'promo_name': '$20 Off',
            'description': 'Save $20 on bookings over $100',
            'discount_type': 'FixedAmount',
            'discount_value': 20.0,
            'min_purchase_amount': 100.0,
            'max_total_uses': 50,
            'max_uses_per_customer': 2,
            'current_uses': 12,
            'valid_from': today,
            'valid_to': today + timedelta(days=30),
            'status': 'Active'
        }
    ]
    
    for promo in promo_codes:
        try:
            if not frappe.db.exists('BZ Promo Code', promo['promo_code']):
                doc = frappe.get_doc(promo)
                doc.insert(ignore_permissions=True)
                frappe.db.commit()
                log(f"✓ Created promo code: {doc.name}")
                stats['created'] += 1
            else:
                log(f"○ Skipped existing: {promo['promo_code']}")
                stats['skipped'] += 1
        except Exception as e:
            log(f"✗ Failed: {str(e)}")
            stats['failed'] += 1
    
    # ========================================================================
    # SUMMARY
    # ========================================================================
    print("\n" + "="*70)
    print("Sample Data Creation Summary")
    print("="*70)
    print(f"✓ Created:  {stats['created']}")
    print(f"○ Skipped:  {stats['skipped']}")
    print(f"✗ Failed:   {stats['failed']}")
    print(f"Total:      {stats['created'] + stats['skipped'] + stats['failed']}")
    print("="*70)
    print("\n✅ Sample data creation completed!\n")

if __name__ == "__main__":
    create_sample_data()

