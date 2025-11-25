"""
Generate comprehensive test data for BookingZone Calendar
"""

import frappe
from datetime import datetime, timedelta, time
import random
import json

@frappe.whitelist()
def generate_all_test_data():
    """Main function to generate all test data"""
    from frappe import _
    
    log_messages = []
    
    def log(msg):
        print(msg)
        log_messages.append(msg)
    
    try:
        log("\n" + "="*80)
        log("BookingZone Calendar - Test Data Generation")
        log("="*80 + "\n")
        
        # Get or create business
        businesses = frappe.get_all("BZ Business", fields=["name"], limit=1)
        if businesses:
            business = businesses[0].name
            log(f"Using existing business: {business}")
        else:
            business = frappe.get_doc({
                'doctype': 'BZ Business',
                'business_id': 'BUS#TEST001',
                'business_name': 'Test Entertainment Center',
                'business_type': 'Entertainment',
                'email': 'info@testcenter.com',
                'phone': '555-0100',
                'status': 'Active'
            }).insert(ignore_permissions=True)
            business = business.name
            log(f"Created business: {business}")
        
        frappe.db.commit()
        
        # Create/Get Outlet
        outlets = frappe.get_all("BZ Outlet", filters={'outlet_id': 'OUT#MAIN'}, limit=1)
        if outlets:
            outlet = outlets[0].name
            log(f"Using existing outlet: {outlet}")
        else:
            outlet_doc = frappe.get_doc({
                'doctype': 'BZ Outlet',
                'outlet_id': 'OUT#MAIN',
                'outlet_name': 'Main Location - Downtown',
                'business': business,
                'address': '123 Entertainment Blvd',
                'city': 'Metropolis',
                'state': 'CA',
                'zip_code': '90001',
                'phone': '555-0100',
                'email': 'downtown@testcenter.com',
                'status': 'Active'
            }).insert(ignore_permissions=True)
            outlet = outlet_doc.name
            log(f"Created outlet: {outlet}")
        
        frappe.db.commit()
        
        # Create Service Categories
        log("\n1. Creating Service Categories...")
        categories_data = [
            {'id': 'CAT#BOWL', 'name': 'Bowling'},
            {'id': 'CAT#PARTY', 'name': 'Birthday Parties'},
            {'id': 'CAT#LASER', 'name': 'Laser Tag'},
        ]
        
        categories = {}
        for cat in categories_data:
            existing = frappe.get_all("BZ Service Category", filters={'category_id': cat['id']}, limit=1)
            if existing:
                categories[cat['id']] = existing[0].name
            else:
                doc = frappe.get_doc({
                    'doctype': 'BZ Service Category',
                    'category_id': cat['id'],
                    'category_name': cat['name'],
                    'business': business,
                    'sort_order': 1,
                    'status': 'Active'
                }).insert(ignore_permissions=True)
                categories[cat['id']] = doc.name
        
        log(f"✓ Categories ready: {len(categories)}")
        frappe.db.commit()
        
        # Create Venues
        log("\n2. Creating Venues...")
        venues = []
        for i in range(1, 11):  # 10 bowling lanes
            venue_id = f'VEN#BOWL{i:02d}'
            existing = frappe.get_all("BZ Venue", filters={'venue_id': venue_id}, limit=1)
            if existing:
                venues.append(existing[0].name)
            else:
                doc = frappe.get_doc({
                    'doctype': 'BZ Venue',
                    'venue_id': venue_id,
                    'business': business,
                    'outlet': outlet,
                    'venue_name': f'Bowling Lane {i}',
                    'venue_type': 'Lane',
                    'capacity': 6,
                    'status': 'Active'
                }).insert(ignore_permissions=True)
                venues.append(doc.name)
        
        log(f"✓ Venues ready: {len(venues)}")
        frappe.db.commit()
        
        # Create Service Items
        log("\n3. Creating Service Items...")
        service_items_data = [
            {'id': 'ITEM#BOWL1H', 'name': 'Bowling - 1 Hour', 'price': 45, 'duration': 60, 'cat': 'CAT#BOWL'},
            {'id': 'ITEM#BOWL2H', 'name': 'Bowling - 2 Hours', 'price': 80, 'duration': 120, 'cat': 'CAT#BOWL'},
            {'id': 'ITEM#PARTYBSC', 'name': 'Birthday Party', 'price': 250, 'duration': 120, 'cat': 'CAT#PARTY'},
            {'id': 'ITEM#LASER1', 'name': 'Laser Tag', 'price': 20, 'duration': 30, 'cat': 'CAT#LASER'},
        ]
        
        service_items = []
        for item in service_items_data:
            existing = frappe.get_all("BZ Service Item", filters={'service_item_id': item['id']}, limit=1)
            if existing:
                service_items.append({
                    'name': existing[0].name,
                    'duration': item['duration'],
                    'price': item['price']
                })
            else:
                doc = frappe.get_doc({
                    'doctype': 'BZ Service Item',
                    'service_item_id': item['id'],
                    'business': business,
                    'outlet': outlet,
                    'service_category': categories[item['cat']],
                    'item_name': item['name'],
                    'item_code': item['id'].replace('ITEM#', ''),
                    'item_type': 'Reservation',
                    'base_price': item['price'],
                    'currency': 'USD',
                    'duration_value': item['duration'],
                    'duration_unit': 'Minute',
                    'status': 'Active'
                }).insert(ignore_permissions=True)
                service_items.append({
                    'name': doc.name,
                    'duration': item['duration'],
                    'price': item['price']
                })
        
        log(f"✓ Service items ready: {len(service_items)}")
        frappe.db.commit()
        
        # Create Customers
        log("\n4. Creating Customers...")
        first_names = ['John', 'Jane', 'Michael', 'Sarah', 'David', 'Emily', 'Robert', 'Lisa', 'James', 'Mary']
        last_names = ['Smith', 'Johnson', 'Williams', 'Brown', 'Jones', 'Garcia', 'Miller', 'Davis']
        
        customers = []
        for i in range(50):  # 50 customers
            cust_id = f'CUST#TEST{i+1:03d}'
            existing = frappe.get_all("BZ Customer", filters={'customer_id': cust_id}, limit=1)
            if existing:
                customers.append(existing[0].name)
            else:
                first = random.choice(first_names)
                last = random.choice(last_names)
                doc = frappe.get_doc({
                    'doctype': 'BZ Customer',
                    'customer_id': cust_id,
                    'first_name': first,
                    'last_name': last,
                    'email': f'{first.lower()}.{last.lower()}{i}@test.com',
                    'phone': f'555-{random.randint(1000, 9999)}',
                    'status': 'Active'
                }).insert(ignore_permissions=True)
                customers.append(doc.name)
        
        log(f"✓ Customers ready: {len(customers)}")
        frappe.db.commit()
        
        # Delete existing test bookings
        log("\n5. Cleaning up old test bookings...")
        try:
            # Delete booking items first (due to foreign key)
            frappe.db.sql("DELETE FROM `tabBZ Booking Item` WHERE booking_item_id LIKE 'BKITM#NOV%' OR booking_item_id LIKE 'BKITM#DEC%'")
            # Delete bookings
            frappe.db.sql("DELETE FROM `tabBZ Booking` WHERE booking_id LIKE 'BKN#NOV%' OR booking_id LIKE 'BKN#DEC%'")
            frappe.db.commit()
            log("✓ Cleaned up old test bookings")
        except Exception as e:
            log(f"  Note: {str(e)[:100]}")
        
        # Create Bookings
        log("\n6. Creating Bookings (this will take a few minutes)...")
        
        total_created = 0
        first_error = None
        
        # November 2025
        for day in range(1, 31):  # 30 days
            date = datetime(2025, 11, day)
            for _ in range(17):  # 17 bookings per day = ~500 for month
                try:
                    customer = random.choice(customers)
                    service_item = random.choice(service_items)
                    venue = random.choice(venues)
                    hour = random.randint(9, 21)
                    
                    booking_id = f'BKN#NOV{day:02d}{_:02d}'
                    start_time = time(hour, 0)
                    end_time = (datetime.combine(date, start_time) + timedelta(minutes=service_item['duration'])).time()
                    
                    booking_statuses = ['Confirmed', 'Pending', 'Confirmed']
                    item_statuses = ['Active', 'Active', 'Completed']
                    payments = ['Paid', 'Partial', 'Paid']
                    
                    # Get venue name
                    venue_doc = frappe.get_doc("BZ Venue", venue)
                    
                    booking = frappe.get_doc({
                        'doctype': 'BZ Booking',
                        'booking_id': booking_id,
                        'business': business,
                        'outlet': outlet,
                        'customer': customer,
                        'booking_date': date.strftime('%Y-%m-%d'),
                        'booking_time': start_time.strftime('%H:%M:%S'),
                        'booking_status': random.choice(booking_statuses),
                        'total_amount': service_item['price'],
                        'paid_amount': service_item['price'] if random.choice(payments) == 'Paid' else service_item['price'] * 0.5,
                        'currency': 'USD',
                        'payment_status': random.choice(payments)
                    }).insert(ignore_permissions=True)
                    
                    # Create booking item
                    frappe.get_doc({
                        'doctype': 'BZ Booking Item',
                        'booking_item_id': f'BKITM#NOV{day:02d}{_:02d}',
                        'booking': booking.name,
                        'service_item': service_item['name'],
                        'item_name': 'Test Item',
                        'item_type': 'Reservation',
                        'booking_date': date.strftime('%Y-%m-%d'),
                        'start_time': start_time.strftime('%H:%M:%S'),
                        'end_time': end_time.strftime('%H:%M:%S'),
                        'total_guests': random.randint(2, 6),
                        'unit_price': service_item['price'],
                        'total_amount': service_item['price'],
                        'item_status': random.choice(item_statuses),
                        'venue_list': json.dumps([{'venue_name': venue_doc.venue_name}])
                    }).insert(ignore_permissions=True)
                    
                    total_created += 1
                except Exception as e:
                    if not first_error:
                        first_error = str(e)
                        log(f"  First error: {first_error[:150]}")
                    continue
            
            if day % 5 == 0:
                frappe.db.commit()
                log(f"  November: {day}/30 days ({total_created} bookings)")
        
        nov_count = total_created
        
        # December 2025
        for day in range(1, 32):  # 31 days
            date = datetime(2025, 12, day)
            for _ in range(16):  # 16 bookings per day = ~500 for month
                try:
                    customer = random.choice(customers)
                    service_item = random.choice(service_items)
                    venue = random.choice(venues)
                    hour = random.randint(9, 21)
                    
                    booking_id = f'BKN#DEC{day:02d}{_:02d}'
                    start_time = time(hour, 0)
                    end_time = (datetime.combine(date, start_time) + timedelta(minutes=service_item['duration'])).time()
                    
                    booking_statuses = ['Confirmed', 'Pending', 'Confirmed']
                    item_statuses = ['Active', 'Active', 'Completed']
                    payments = ['Paid', 'Partial', 'Paid']
                    
                    # Get venue name
                    venue_doc = frappe.get_doc("BZ Venue", venue)
                    
                    booking = frappe.get_doc({
                        'doctype': 'BZ Booking',
                        'booking_id': booking_id,
                        'business': business,
                        'outlet': outlet,
                        'customer': customer,
                        'booking_date': date.strftime('%Y-%m-%d'),
                        'booking_time': start_time.strftime('%H:%M:%S'),
                        'booking_status': random.choice(booking_statuses),
                        'total_amount': service_item['price'],
                        'paid_amount': service_item['price'] if random.choice(payments) == 'Paid' else service_item['price'] * 0.5,
                        'currency': 'USD',
                        'payment_status': random.choice(payments)
                    }).insert(ignore_permissions=True)
                    
                    # Create booking item
                    frappe.get_doc({
                        'doctype': 'BZ Booking Item',
                        'booking_item_id': f'BKITM#DEC{day:02d}{_:02d}',
                        'booking': booking.name,
                        'service_item': service_item['name'],
                        'item_name': 'Test Item',
                        'item_type': 'Reservation',
                        'booking_date': date.strftime('%Y-%m-%d'),
                        'start_time': start_time.strftime('%H:%M:%S'),
                        'end_time': end_time.strftime('%H:%M:%S'),
                        'total_guests': random.randint(2, 6),
                        'unit_price': service_item['price'],
                        'total_amount': service_item['price'],
                        'item_status': random.choice(item_statuses),
                        'venue_list': json.dumps([{'venue_name': venue_doc.venue_name}])
                    }).insert(ignore_permissions=True)
                    
                    total_created += 1
                except Exception as e:
                    if not first_error:
                        first_error = str(e)
                    continue
            
            if day % 5 == 0:
                frappe.db.commit()
                log(f"  December: {day}/31 days ({total_created - nov_count} bookings)")
        
        frappe.db.commit()
        
        log(f"\n✓ November bookings: {nov_count}")
        log(f"✓ December bookings: {total_created - nov_count}")
        log(f"✓ Total bookings: {total_created}")
        
        log("\n" + "="*80)
        log("✅ Test Data Generation Complete!")
        log("="*80)
        log("\nAccess Calendar: http://bzfrappe.localhost:8000/app/booking-calendar\n")
        
        return {
            'success': True,
            'message': 'Test data generated successfully',
            'total_bookings': total_created,
            'november_bookings': nov_count,
            'december_bookings': total_created - nov_count
        }
        
    except Exception as e:
        log(f"\n✗ Error: {str(e)}")
        frappe.db.rollback()
        return {
            'success': False,
            'message': str(e)
        }

