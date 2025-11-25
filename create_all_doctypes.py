#!/usr/bin/env python3
"""
Complete BookingZone DocType Setup
Creates all 35 DocTypes matching the NestJS application
"""

import frappe
from frappe.custom.doctype.custom_field.custom_field import create_custom_fields

def create_doctype_if_not_exists(doctype_dict):
    """Helper to create DocType if it doesn't exist"""
    doctype_name = doctype_dict["name"]
    if frappe.db.exists("DocType", doctype_name):
        print(f"  ✓ {doctype_name} already exists")
        return False
    
    doc = frappe.get_doc(doctype_dict)
    doc.insert()
    frappe.db.commit()
    print(f"  ✓ Created {doctype_name}")
    return True

# ============================================================================
# CORE BUSINESS ENTITIES
# ============================================================================

def create_business_group():
    """Create Business Group DocType"""
    return create_doctype_if_not_exists({
        "doctype": "DocType",
        "name": "BZ Business Group",
        "module": "BookingZone",
        "custom": 1,
        "naming_rule": "By fieldname",
        "autoname": "field:group_id",
        "fields": [
            {"fieldname": "group_id", "fieldtype": "Data", "label": "Group ID", "reqd": 1, "unique": 1},
            {"fieldname": "business", "fieldtype": "Link", "label": "Business", "options": "BZ Business", "reqd": 1},
            {"fieldname": "group_name", "fieldtype": "Data", "label": "Group Name", "reqd": 1},
            {"fieldname": "description", "fieldtype": "Text", "label": "Description"},
            {"fieldname": "group_settings", "fieldtype": "JSON", "label": "Group Settings"},
            {"fieldname": "status", "fieldtype": "Select", "label": "Status", "options": "Active\nInactive", "default": "Active"},
            {"fieldname": "is_deleted", "fieldtype": "Check", "label": "Is Deleted", "default": 0, "hidden": 1}
        ],
        "permissions": [{"role": "System Manager", "read": 1, "write": 1, "create": 1, "delete": 1}]
    })

def create_service_category():
    """Create Service Category DocType"""
    return create_doctype_if_not_exists({
        "doctype": "DocType",
        "name": "BZ Service Category",
        "module": "BookingZone",
        "custom": 1,
        "naming_rule": "By fieldname",
        "autoname": "field:category_id",
        "fields": [
            {"fieldname": "category_id", "fieldtype": "Data", "label": "Category ID", "reqd": 1, "unique": 1},
            {"fieldname": "business", "fieldtype": "Link", "label": "Business", "options": "BZ Business", "reqd": 1},
            {"fieldname": "category_name", "fieldtype": "Data", "label": "Category Name", "reqd": 1},
            {"fieldname": "description", "fieldtype": "Text", "label": "Description"},
            {"fieldname": "icon", "fieldtype": "Data", "label": "Icon"},
            {"fieldname": "sort_order", "fieldtype": "Int", "label": "Sort Order", "default": 0},
            {"fieldname": "status", "fieldtype": "Select", "label": "Status", "options": "Active\nInactive", "default": "Active"},
            {"fieldname": "is_deleted", "fieldtype": "Check", "label": "Is Deleted", "default": 0, "hidden": 1}
        ],
        "permissions": [{"role": "System Manager", "read": 1, "write": 1, "create": 1, "delete": 1}]
    })

# ============================================================================
# USER MANAGEMENT
# ============================================================================

def create_manager():
    """Create Manager DocType"""
    return create_doctype_if_not_exists({
        "doctype": "DocType",
        "name": "BZ Manager",
        "module": "BookingZone",
        "custom": 1,
        "naming_rule": "By fieldname",
        "autoname": "field:manager_id",
        "fields": [
            {"fieldname": "manager_id", "fieldtype": "Data", "label": "Manager ID", "reqd": 1, "unique": 1},
            {"fieldname": "business", "fieldtype": "Link", "label": "Business", "options": "BZ Business", "reqd": 1},
            {"fieldname": "first_name", "fieldtype": "Data", "label": "First Name", "reqd": 1},
            {"fieldname": "last_name", "fieldtype": "Data", "label": "Last Name", "reqd": 1},
            {"fieldname": "email", "fieldtype": "Data", "label": "Email", "options": "Email", "reqd": 1, "unique": 1},
            {"fieldname": "phone", "fieldtype": "Data", "label": "Phone"},
            {"fieldname": "column_break_1", "fieldtype": "Column Break"},
            {"fieldname": "cognito_user_id", "fieldtype": "Data", "label": "Cognito User ID"},
            {"fieldname": "role", "fieldtype": "Select", "label": "Role", "options": "Admin\nManager\nStaff\nViewer", "reqd": 1},
            {"fieldname": "status", "fieldtype": "Select", "label": "Status", "options": "Active\nInactive", "default": "Active"},
            {"fieldname": "is_deleted", "fieldtype": "Check", "label": "Is Deleted", "default": 0, "hidden": 1}
        ],
        "permissions": [{"role": "System Manager", "read": 1, "write": 1, "create": 1, "delete": 1}]
    })

def create_manager_outlet():
    """Create Manager Outlet Assignment DocType"""
    return create_doctype_if_not_exists({
        "doctype": "DocType",
        "name": "BZ Manager Outlet",
        "module": "BookingZone",
        "custom": 1,
        "fields": [
            {"fieldname": "manager", "fieldtype": "Link", "label": "Manager", "options": "BZ Manager", "reqd": 1},
            {"fieldname": "outlet", "fieldtype": "Link", "label": "Outlet", "options": "BZ Outlet", "reqd": 1},
            {"fieldname": "permissions", "fieldtype": "JSON", "label": "Permissions"},
            {"fieldname": "is_active", "fieldtype": "Check", "label": "Is Active", "default": 1}
        ],
        "permissions": [{"role": "System Manager", "read": 1, "write": 1, "create": 1, "delete": 1}]
    })

def create_customer_favorite():
    """Create Customer Favorite DocType"""
    return create_doctype_if_not_exists({
        "doctype": "DocType",
        "name": "BZ Customer Favorite",
        "module": "BookingZone",
        "custom": 1,
        "fields": [
            {"fieldname": "customer", "fieldtype": "Link", "label": "Customer", "options": "BZ Customer", "reqd": 1},
            {"fieldname": "entity_type", "fieldtype": "Select", "label": "Entity Type", "options": "Outlet\nService Item", "reqd": 1},
            {"fieldname": "entity_id", "fieldtype": "Data", "label": "Entity ID", "reqd": 1}
        ],
        "permissions": [{"role": "System Manager", "read": 1, "write": 1, "create": 1, "delete": 1}]
    })

def create_membership_plan():
    """Create Membership Plan DocType"""
    return create_doctype_if_not_exists({
        "doctype": "DocType",
        "name": "BZ Membership Plan",
        "module": "BookingZone",
        "custom": 1,
        "naming_rule": "By fieldname",
        "autoname": "field:plan_id",
        "fields": [
            {"fieldname": "plan_id", "fieldtype": "Data", "label": "Plan ID", "reqd": 1, "unique": 1},
            {"fieldname": "business", "fieldtype": "Link", "label": "Business", "options": "BZ Business", "reqd": 1},
            {"fieldname": "outlet", "fieldtype": "Link", "label": "Outlet", "options": "BZ Outlet"},
            {"fieldname": "plan_name", "fieldtype": "Data", "label": "Plan Name", "reqd": 1},
            {"fieldname": "description", "fieldtype": "Text", "label": "Description"},
            {"fieldname": "column_break_1", "fieldtype": "Column Break"},
            {"fieldname": "monthly_price", "fieldtype": "Currency", "label": "Monthly Price"},
            {"fieldname": "annual_price", "fieldtype": "Currency", "label": "Annual Price"},
            {"fieldname": "discount_percentage", "fieldtype": "Float", "label": "Discount %"},
            {"fieldname": "benefits", "fieldtype": "JSON", "label": "Benefits"},
            {"fieldname": "status", "fieldtype": "Select", "label": "Status", "options": "Active\nInactive", "default": "Active"},
            {"fieldname": "is_deleted", "fieldtype": "Check", "label": "Is Deleted", "default": 0, "hidden": 1}
        ],
        "permissions": [{"role": "System Manager", "read": 1, "write": 1, "create": 1, "delete": 1}]
    })

def create_customer_membership():
    """Create Customer Membership DocType"""
    return create_doctype_if_not_exists({
        "doctype": "DocType",
        "name": "BZ Customer Membership",
        "module": "BookingZone",
        "custom": 1,
        "naming_rule": "By fieldname",
        "autoname": "field:membership_number",
        "fields": [
            {"fieldname": "membership_number", "fieldtype": "Data", "label": "Membership Number", "reqd": 1, "unique": 1},
            {"fieldname": "customer", "fieldtype": "Link", "label": "Customer", "options": "BZ Customer", "reqd": 1},
            {"fieldname": "membership_plan", "fieldtype": "Link", "label": "Membership Plan", "options": "BZ Membership Plan", "reqd": 1},
            {"fieldname": "column_break_1", "fieldtype": "Column Break"},
            {"fieldname": "start_date", "fieldtype": "Date", "label": "Start Date", "reqd": 1},
            {"fieldname": "end_date", "fieldtype": "Date", "label": "End Date", "reqd": 1},
            {"fieldname": "payment_frequency", "fieldtype": "Select", "label": "Payment Frequency", "options": "Monthly\nAnnual"},
            {"fieldname": "last_payment_date", "fieldtype": "Date", "label": "Last Payment Date"},
            {"fieldname": "next_billing_date", "fieldtype": "Date", "label": "Next Billing Date"},
            {"fieldname": "membership_status", "fieldtype": "Select", "label": "Status", "options": "Active\nSuspended\nExpired\nCancelled", "default": "Active"}
        ],
        "permissions": [{"role": "System Manager", "read": 1, "write": 1, "create": 1, "delete": 1}]
    })

# ============================================================================
# VENUE & RESOURCE MANAGEMENT
# ============================================================================

def create_service_item():
    """Create Service Item DocType"""
    return create_doctype_if_not_exists({
        "doctype": "DocType",
        "name": "BZ Service Item",
        "module": "BookingZone",
        "custom": 1,
        "naming_rule": "By fieldname",
        "autoname": "field:service_item_id",
        "track_changes": 1,
        "fields": [
            {"fieldname": "service_item_id", "fieldtype": "Data", "label": "Service Item ID", "reqd": 1, "unique": 1},
            {"fieldname": "business", "fieldtype": "Link", "label": "Business", "options": "BZ Business", "reqd": 1},
            {"fieldname": "outlet", "fieldtype": "Link", "label": "Outlet", "options": "BZ Outlet", "reqd": 1},
            {"fieldname": "service_category", "fieldtype": "Link", "label": "Service Category", "options": "BZ Service Category"},
            {"fieldname": "column_break_1", "fieldtype": "Column Break"},
            {"fieldname": "item_name", "fieldtype": "Data", "label": "Item Name", "reqd": 1},
            {"fieldname": "item_code", "fieldtype": "Data", "label": "Item Code"},
            {"fieldname": "item_type", "fieldtype": "Select", "label": "Item Type", "options": "Reservation\nBuyNow\nMembership\nGiftCard\nPartyEvent\nAddon", "reqd": 1},
            {"fieldname": "plan_type", "fieldtype": "Select", "label": "Plan Type", "options": "PerPerson\nPerSlot\nPerBooking\nPerHour"},
            {"fieldname": "section_break_1", "fieldtype": "Section Break", "label": "Description & Media"},
            {"fieldname": "description", "fieldtype": "Text Editor", "label": "Description"},
            {"fieldname": "image_url", "fieldtype": "Data", "label": "Image URL"},
            {"fieldname": "gallery_images", "fieldtype": "JSON", "label": "Gallery Images"},
            {"fieldname": "section_break_2", "fieldtype": "Section Break", "label": "Pricing"},
            {"fieldname": "base_price", "fieldtype": "Currency", "label": "Base Price", "reqd": 1},
            {"fieldname": "currency", "fieldtype": "Link", "label": "Currency", "options": "Currency", "default": "USD"},
            {"fieldname": "column_break_2", "fieldtype": "Column Break"},
            {"fieldname": "require_deposit", "fieldtype": "Check", "label": "Require Deposit"},
            {"fieldname": "deposit_amount", "fieldtype": "Currency", "label": "Deposit Amount"},
            {"fieldname": "deposit_type", "fieldtype": "Select", "label": "Deposit Type", "options": "Fixed\nPercentage"},
            {"fieldname": "section_break_3", "fieldtype": "Section Break", "label": "Capacity & Duration"},
            {"fieldname": "min_guests", "fieldtype": "Int", "label": "Min Guests", "default": 1},
            {"fieldname": "max_guests", "fieldtype": "Int", "label": "Max Guests", "default": 1},
            {"fieldname": "max_guests_per_slot", "fieldtype": "Int", "label": "Max Guests Per Slot"},
            {"fieldname": "column_break_3", "fieldtype": "Column Break"},
            {"fieldname": "duration_minutes", "fieldtype": "Int", "label": "Duration (Minutes)"},
            {"fieldname": "buffer_minutes", "fieldtype": "Int", "label": "Buffer (Minutes)", "default": 0},
            {"fieldname": "section_break_4", "fieldtype": "Section Break", "label": "Configuration"},
            {"fieldname": "pricing_config", "fieldtype": "JSON", "label": "Pricing Config"},
            {"fieldname": "availability_config", "fieldtype": "JSON", "label": "Availability Config"},
            {"fieldname": "booking_rules", "fieldtype": "JSON", "label": "Booking Rules"},
            {"fieldname": "column_break_4", "fieldtype": "Column Break"},
            {"fieldname": "reserve_cloud_tag", "fieldtype": "Data", "label": "Reserve Cloud Tag"},
            {"fieldname": "section_break_5", "fieldtype": "Section Break", "label": "Availability"},
            {"fieldname": "is_online_booking_enabled", "fieldtype": "Check", "label": "Online Booking", "default": 1},
            {"fieldname": "is_walk_in_enabled", "fieldtype": "Check", "label": "Walk-in", "default": 1},
            {"fieldname": "start_date", "fieldtype": "Date", "label": "Start Date"},
            {"fieldname": "end_date", "fieldtype": "Date", "label": "End Date"},
            {"fieldname": "column_break_5", "fieldtype": "Column Break"},
            {"fieldname": "status", "fieldtype": "Select", "label": "Status", "options": "Active\nInactive", "default": "Active"},
            {"fieldname": "is_deleted", "fieldtype": "Check", "label": "Is Deleted", "default": 0, "hidden": 1}
        ],
        "permissions": [{"role": "System Manager", "read": 1, "write": 1, "create": 1, "delete": 1}]
    })

def create_service_item_schedule():
    """Create Service Item Schedule DocType"""
    return create_doctype_if_not_exists({
        "doctype": "DocType",
        "name": "BZ Service Item Schedule",
        "module": "BookingZone",
        "custom": 1,
        "naming_rule": "By fieldname",
        "autoname": "field:schedule_id",
        "fields": [
            {"fieldname": "schedule_id", "fieldtype": "Data", "label": "Schedule ID", "reqd": 1, "unique": 1},
            {"fieldname": "service_item", "fieldtype": "Link", "label": "Service Item", "options": "BZ Service Item", "reqd": 1},
            {"fieldname": "day_of_week", "fieldtype": "Select", "label": "Day of Week", "options": "Monday\nTuesday\nWednesday\nThursday\nFriday\nSaturday\nSunday\nAll", "reqd": 1},
            {"fieldname": "column_break_1", "fieldtype": "Column Break"},
            {"fieldname": "start_time", "fieldtype": "Time", "label": "Start Time", "reqd": 1},
            {"fieldname": "end_time", "fieldtype": "Time", "label": "End Time", "reqd": 1},
            {"fieldname": "override_price", "fieldtype": "Currency", "label": "Override Price"},
            {"fieldname": "section_break_1", "fieldtype": "Section Break"},
            {"fieldname": "slot_duration_minutes", "fieldtype": "Int", "label": "Slot Duration"},
            {"fieldname": "slot_capacity", "fieldtype": "Int", "label": "Slot Capacity"},
            {"fieldname": "available_slots", "fieldtype": "Int", "label": "Available Slots"},
            {"fieldname": "column_break_2", "fieldtype": "Column Break"},
            {"fieldname": "effective_from", "fieldtype": "Date", "label": "Effective From"},
            {"fieldname": "effective_to", "fieldtype": "Date", "label": "Effective To"},
            {"fieldname": "is_active", "fieldtype": "Check", "label": "Is Active", "default": 1}
        ],
        "permissions": [{"role": "System Manager", "read": 1, "write": 1, "create": 1, "delete": 1}]
    })

def create_venue():
    """Create Venue DocType"""
    return create_doctype_if_not_exists({
        "doctype": "DocType",
        "name": "BZ Venue",
        "module": "BookingZone",
        "custom": 1,
        "naming_rule": "By fieldname",
        "autoname": "field:venue_id",
        "fields": [
            {"fieldname": "venue_id", "fieldtype": "Data", "label": "Venue ID", "reqd": 1, "unique": 1},
            {"fieldname": "outlet", "fieldtype": "Link", "label": "Outlet", "options": "BZ Outlet", "reqd": 1},
            {"fieldname": "venue_name", "fieldtype": "Data", "label": "Venue Name", "reqd": 1},
            {"fieldname": "venue_type", "fieldtype": "Select", "label": "Venue Type", "options": "Lane\nRoom\nCourt\nTable\nBay\nField\nOther", "reqd": 1},
            {"fieldname": "venue_code", "fieldtype": "Data", "label": "Venue Code"},
            {"fieldname": "column_break_1", "fieldtype": "Column Break"},
            {"fieldname": "description", "fieldtype": "Text", "label": "Description"},
            {"fieldname": "capacity", "fieldtype": "Int", "label": "Capacity", "default": 1},
            {"fieldname": "venue_settings", "fieldtype": "JSON", "label": "Venue Settings"},
            {"fieldname": "status", "fieldtype": "Select", "label": "Status", "options": "Active\nInactive\nMaintenance", "default": "Active"},
            {"fieldname": "is_deleted", "fieldtype": "Check", "label": "Is Deleted", "default": 0, "hidden": 1}
        ],
        "permissions": [{"role": "System Manager", "read": 1, "write": 1, "create": 1, "delete": 1}]
    })

def create_venue_resource():
    """Create Venue Resource DocType"""
    return create_doctype_if_not_exists({
        "doctype": "DocType",
        "name": "BZ Venue Resource",
        "module": "BookingZone",
        "custom": 1,
        "naming_rule": "By fieldname",
        "autoname": "field:resource_id",
        "fields": [
            {"fieldname": "resource_id", "fieldtype": "Data", "label": "Resource ID", "reqd": 1, "unique": 1},
            {"fieldname": "venue", "fieldtype": "Link", "label": "Venue", "options": "BZ Venue", "reqd": 1},
            {"fieldname": "service_item", "fieldtype": "Link", "label": "Service Item", "options": "BZ Service Item"},
            {"fieldname": "resource_name", "fieldtype": "Data", "label": "Resource Name", "reqd": 1},
            {"fieldname": "resource_code", "fieldtype": "Data", "label": "Resource Code"},
            {"fieldname": "column_break_1", "fieldtype": "Column Break"},
            {"fieldname": "capacity", "fieldtype": "Int", "label": "Capacity", "default": 1},
            {"fieldname": "status", "fieldtype": "Select", "label": "Status", "options": "Available\nUnavailable\nMaintenance", "default": "Available"},
            {"fieldname": "is_deleted", "fieldtype": "Check", "label": "Is Deleted", "default": 0, "hidden": 1}
        ],
        "permissions": [{"role": "System Manager", "read": 1, "write": 1, "create": 1, "delete": 1}]
    })

def create_resource_block():
    """Create Resource Block DocType"""
    return create_doctype_if_not_exists({
        "doctype": "DocType",
        "name": "BZ Resource Block",
        "module": "BookingZone",
        "custom": 1,
        "naming_rule": "By fieldname",
        "autoname": "field:block_id",
        "fields": [
            {"fieldname": "block_id", "fieldtype": "Data", "label": "Block ID", "reqd": 1, "unique": 1},
            {"fieldname": "outlet", "fieldtype": "Link", "label": "Outlet", "options": "BZ Outlet", "reqd": 1},
            {"fieldname": "venue_resource", "fieldtype": "Link", "label": "Venue Resource", "options": "BZ Venue Resource"},
            {"fieldname": "block_title", "fieldtype": "Data", "label": "Block Title", "reqd": 1},
            {"fieldname": "block_type", "fieldtype": "Select", "label": "Block Type", "options": "Maintenance\nEvent\nPrivate\nOther"},
            {"fieldname": "column_break_1", "fieldtype": "Column Break"},
            {"fieldname": "block_date", "fieldtype": "Date", "label": "Block Date", "reqd": 1},
            {"fieldname": "start_time", "fieldtype": "Time", "label": "Start Time", "reqd": 1},
            {"fieldname": "end_time", "fieldtype": "Time", "label": "End Time", "reqd": 1},
            {"fieldname": "section_break_1", "fieldtype": "Section Break"},
            {"fieldname": "notes", "fieldtype": "Text", "label": "Notes"},
            {"fieldname": "is_recurring", "fieldtype": "Check", "label": "Is Recurring"},
            {"fieldname": "recurrence_pattern", "fieldtype": "JSON", "label": "Recurrence Pattern"},
            {"fieldname": "status", "fieldtype": "Select", "label": "Status", "options": "Active\nInactive", "default": "Active"},
            {"fieldname": "is_deleted", "fieldtype": "Check", "label": "Is Deleted", "default": 0, "hidden": 1}
        ],
        "permissions": [{"role": "System Manager", "read": 1, "write": 1, "create": 1, "delete": 1}]
    })

# ============================================================================
# BOOKING SYSTEM
# ============================================================================

def create_booking():
    """Create Booking DocType"""
    return create_doctype_if_not_exists({
        "doctype": "DocType",
        "name": "BZ Booking",
        "module": "BookingZone",
        "custom": 1,
        "naming_rule": "By fieldname",
        "autoname": "field:booking_id",
        "track_changes": 1,
        "fields": [
            {"fieldname": "booking_id", "fieldtype": "Data", "label": "Booking ID", "reqd": 1, "unique": 1, "in_list_view": 1},
            {"fieldname": "business", "fieldtype": "Link", "label": "Business", "options": "BZ Business", "reqd": 1},
            {"fieldname": "outlet", "fieldtype": "Link", "label": "Outlet", "options": "BZ Outlet", "reqd": 1, "in_list_view": 1},
            {"fieldname": "customer", "fieldtype": "Link", "label": "Customer", "options": "BZ Customer"},
            {"fieldname": "column_break_1", "fieldtype": "Column Break"},
            {"fieldname": "guest_name", "fieldtype": "Data", "label": "Guest Name"},
            {"fieldname": "guest_email", "fieldtype": "Data", "label": "Guest Email", "options": "Email"},
            {"fieldname": "guest_phone", "fieldtype": "Data", "label": "Guest Phone"},
            {"fieldname": "section_break_1", "fieldtype": "Section Break", "label": "Booking Details"},
            {"fieldname": "booking_date", "fieldtype": "Date", "label": "Booking Date", "reqd": 1, "in_list_view": 1},
            {"fieldname": "booking_time", "fieldtype": "Time", "label": "Booking Time"},
            {"fieldname": "check_in_time", "fieldtype": "Datetime", "label": "Check-in Time"},
            {"fieldname": "check_out_time", "fieldtype": "Datetime", "label": "Check-out Time"},
            {"fieldname": "total_guests", "fieldtype": "Int", "label": "Total Guests", "default": 1},
            {"fieldname": "section_break_2", "fieldtype": "Section Break", "label": "Financial"},
            {"fieldname": "subtotal", "fieldtype": "Currency", "label": "Subtotal", "default": 0},
            {"fieldname": "tax_amount", "fieldtype": "Currency", "label": "Tax Amount", "default": 0},
            {"fieldname": "discount_amount", "fieldtype": "Currency", "label": "Discount Amount", "default": 0},
            {"fieldname": "service_fee", "fieldtype": "Currency", "label": "Service Fee", "default": 0},
            {"fieldname": "column_break_2", "fieldtype": "Column Break"},
            {"fieldname": "total_amount", "fieldtype": "Currency", "label": "Total Amount", "reqd": 1, "in_list_view": 1},
            {"fieldname": "paid_amount", "fieldtype": "Currency", "label": "Paid Amount", "default": 0},
            {"fieldname": "refund_amount", "fieldtype": "Currency", "label": "Refund Amount", "default": 0},
            {"fieldname": "balance_amount", "fieldtype": "Currency", "label": "Balance Amount", "default": 0},
            {"fieldname": "section_break_3", "fieldtype": "Section Break", "label": "Configuration"},
            {"fieldname": "source", "fieldtype": "Select", "label": "Source", "options": "Web\nMobile\nKiosk\nFrontDesk\nPhone", "default": "Web"},
            {"fieldname": "provider", "fieldtype": "Select", "label": "Provider", "options": "cognito\nguest\nfacebook\ngoogle", "default": "cognito"},
            {"fieldname": "region", "fieldtype": "Data", "label": "Region", "default": "America/New_York"},
            {"fieldname": "column_break_3", "fieldtype": "Column Break"},
            {"fieldname": "is_wait_list", "fieldtype": "Check", "label": "Wait List"},
            {"fieldname": "is_walk_in", "fieldtype": "Check", "label": "Walk-in"},
            {"fieldname": "is_group_booking", "fieldtype": "Check", "label": "Group Booking"},
            {"fieldname": "waiver_status", "fieldtype": "Check", "label": "Waiver Status"},
            {"fieldname": "section_break_4", "fieldtype": "Section Break", "label": "URLs & QR"},
            {"fieldname": "booking_url", "fieldtype": "Data", "label": "Booking URL"},
            {"fieldname": "check_in_url", "fieldtype": "Data", "label": "Check-in URL"},
            {"fieldname": "payment_url", "fieldtype": "Data", "label": "Payment URL"},
            {"fieldname": "kiosk_qr_code", "fieldtype": "Data", "label": "Kiosk QR Code"},
            {"fieldname": "section_break_5", "fieldtype": "Section Break", "label": "Notes"},
            {"fieldname": "customer_notes", "fieldtype": "Text", "label": "Customer Notes"},
            {"fieldname": "internal_notes", "fieldtype": "Text", "label": "Internal Notes"},
            {"fieldname": "cancellation_reason", "fieldtype": "Text", "label": "Cancellation Reason"},
            {"fieldname": "section_break_6", "fieldtype": "Section Break", "label": "Session"},
            {"fieldname": "session_id", "fieldtype": "Data", "label": "Session ID"},
            {"fieldname": "session_status", "fieldtype": "Check", "label": "Session Status"},
            {"fieldname": "expiry_timestamp", "fieldtype": "Int", "label": "Expiry Timestamp"},
            {"fieldname": "payment_timestamp", "fieldtype": "Int", "label": "Payment Timestamp"},
            {"fieldname": "column_break_4", "fieldtype": "Column Break"},
            {"fieldname": "cancelled_at", "fieldtype": "Datetime", "label": "Cancelled At"},
            {"fieldname": "section_break_7", "fieldtype": "Section Break", "label": "Status"},
            {"fieldname": "booking_status", "fieldtype": "Select", "label": "Booking Status", "options": "Pending\nConfirmed\nCheckedIn\nCompleted\nCancelled\nNoShow", "default": "Pending", "in_list_view": 1},
            {"fieldname": "payment_status", "fieldtype": "Select", "label": "Payment Status", "options": "Unpaid\nPartial\nPaid\nRefunded", "default": "Unpaid"},
            {"fieldname": "is_deleted", "fieldtype": "Check", "label": "Is Deleted", "default": 0, "hidden": 1}
        ],
        "permissions": [{"role": "System Manager", "read": 1, "write": 1, "create": 1, "delete": 1}]
    })

def create_booking_item():
    """Create Booking Item DocType"""
    return create_doctype_if_not_exists({
        "doctype": "DocType",
        "name": "BZ Booking Item",
        "module": "BookingZone",
        "custom": 1,
        "naming_rule": "By fieldname",
        "autoname": "field:booking_item_id",
        "fields": [
            {"fieldname": "booking_item_id", "fieldtype": "Data", "label": "Booking Item ID", "reqd": 1, "unique": 1},
            {"fieldname": "booking", "fieldtype": "Link", "label": "Booking", "options": "BZ Booking", "reqd": 1},
            {"fieldname": "service_item", "fieldtype": "Link", "label": "Service Item", "options": "BZ Service Item", "reqd": 1},
            {"fieldname": "item_name", "fieldtype": "Data", "label": "Item Name", "reqd": 1},
            {"fieldname": "item_type", "fieldtype": "Select", "label": "Item Type", "options": "Reservation\nBuyNow\nMembership\nGiftCard\nPartyEvent\nAddon"},
            {"fieldname": "plan_type", "fieldtype": "Select", "label": "Plan Type", "options": "PerPerson\nPerSlot\nPerBooking\nPerHour"},
            {"fieldname": "service_category", "fieldtype": "Data", "label": "Service Category"},
            {"fieldname": "section_break_1", "fieldtype": "Section Break", "label": "Timing"},
            {"fieldname": "booking_date", "fieldtype": "Date", "label": "Booking Date", "reqd": 1},
            {"fieldname": "start_time", "fieldtype": "Time", "label": "Start Time"},
            {"fieldname": "end_time", "fieldtype": "Time", "label": "End Time"},
            {"fieldname": "start_timestamp", "fieldtype": "Int", "label": "Start Timestamp"},
            {"fieldname": "end_timestamp", "fieldtype": "Int", "label": "End Timestamp"},
            {"fieldname": "column_break_1", "fieldtype": "Column Break"},
            {"fieldname": "duration_minutes", "fieldtype": "Int", "label": "Duration (Minutes)"},
            {"fieldname": "buffer_minutes", "fieldtype": "Int", "label": "Buffer (Minutes)", "default": 0},
            {"fieldname": "section_break_2", "fieldtype": "Section Break", "label": "Pricing"},
            {"fieldname": "unit_price", "fieldtype": "Currency", "label": "Unit Price", "reqd": 1},
            {"fieldname": "quantity", "fieldtype": "Int", "label": "Quantity", "default": 1},
            {"fieldname": "discount_amount", "fieldtype": "Currency", "label": "Discount Amount", "default": 0},
            {"fieldname": "column_break_2", "fieldtype": "Column Break"},
            {"fieldname": "tax_amount", "fieldtype": "Currency", "label": "Tax Amount", "default": 0},
            {"fieldname": "total_amount", "fieldtype": "Currency", "label": "Total Amount", "reqd": 1},
            {"fieldname": "section_break_3", "fieldtype": "Section Break", "label": "Guests & Resources"},
            {"fieldname": "total_guests", "fieldtype": "Int", "label": "Total Guests", "default": 1},
            {"fieldname": "guest_details", "fieldtype": "JSON", "label": "Guest Details"},
            {"fieldname": "venue_list", "fieldtype": "JSON", "label": "Venue List"},
            {"fieldname": "resource_ids", "fieldtype": "JSON", "label": "Resource IDs"},
            {"fieldname": "column_break_3", "fieldtype": "Column Break"},
            {"fieldname": "item_config", "fieldtype": "JSON", "label": "Item Config"},
            {"fieldname": "waiver", "fieldtype": "JSON", "label": "Waiver"},
            {"fieldname": "forms_submitted", "fieldtype": "JSON", "label": "Forms Submitted"},
            {"fieldname": "section_break_4", "fieldtype": "Section Break", "label": "Flags"},
            {"fieldname": "is_package_session", "fieldtype": "Check", "label": "Package Session"},
            {"fieldname": "package_status", "fieldtype": "Check", "label": "Package Status"},
            {"fieldname": "check_in", "fieldtype": "Check", "label": "Check In"},
            {"fieldname": "overnight_flag", "fieldtype": "Check", "label": "Overnight Flag"},
            {"fieldname": "column_break_4", "fieldtype": "Column Break"},
            {"fieldname": "is_cart_item", "fieldtype": "Check", "label": "Cart Item"},
            {"fieldname": "game_card_status", "fieldtype": "Check", "label": "Game Card Status"},
            {"fieldname": "item_status", "fieldtype": "Select", "label": "Item Status", "options": "Active\nCancelled\nCompleted", "default": "Active"},
            {"fieldname": "is_deleted", "fieldtype": "Check", "label": "Is Deleted", "default": 0, "hidden": 1}
        ],
        "permissions": [{"role": "System Manager", "read": 1, "write": 1, "create": 1, "delete": 1}]
    })

def create_booking_availability():
    """Create Booking Availability DocType"""
    return create_doctype_if_not_exists({
        "doctype": "DocType",
        "name": "BZ Booking Availability",
        "module": "BookingZone",
        "custom": 1,
        "fields": [
            {"fieldname": "booking", "fieldtype": "Link", "label": "Booking", "options": "BZ Booking", "reqd": 1},
            {"fieldname": "booking_item", "fieldtype": "Link", "label": "Booking Item", "options": "BZ Booking Item", "reqd": 1},
            {"fieldname": "venue_resource", "fieldtype": "Link", "label": "Venue Resource", "options": "BZ Venue Resource", "reqd": 1},
            {"fieldname": "section_break_1", "fieldtype": "Section Break", "label": "Lock Details"},
            {"fieldname": "lock_date", "fieldtype": "Date", "label": "Lock Date", "reqd": 1},
            {"fieldname": "start_time", "fieldtype": "Time", "label": "Start Time", "reqd": 1},
            {"fieldname": "end_time", "fieldtype": "Time", "label": "End Time", "reqd": 1},
            {"fieldname": "column_break_1", "fieldtype": "Column Break"},
            {"fieldname": "start_timestamp", "fieldtype": "Int", "label": "Start Timestamp"},
            {"fieldname": "end_timestamp", "fieldtype": "Int", "label": "End Timestamp"},
            {"fieldname": "expiry_timestamp", "fieldtype": "Int", "label": "Expiry Timestamp"},
            {"fieldname": "is_locked", "fieldtype": "Check", "label": "Is Locked", "default": 1},
            {"fieldname": "lock_status", "fieldtype": "Select", "label": "Lock Status", "options": "Active\nReleased\nExpired\nConfirmed", "default": "Active"}
        ],
        "permissions": [{"role": "System Manager", "read": 1, "write": 1, "create": 1, "delete": 1}]
    })

def create_booking_addon():
    """Create Booking Addon DocType"""
    return create_doctype_if_not_exists({
        "doctype": "DocType",
        "name": "BZ Booking Addon",
        "module": "BookingZone",
        "custom": 1,
        "fields": [
            {"fieldname": "booking", "fieldtype": "Link", "label": "Booking", "options": "BZ Booking", "reqd": 1},
            {"fieldname": "booking_item", "fieldtype": "Link", "label": "Booking Item", "options": "BZ Booking Item"},
            {"fieldname": "addon_item", "fieldtype": "Link", "label": "Addon Item", "options": "BZ Service Item", "reqd": 1},
            {"fieldname": "addon_name", "fieldtype": "Data", "label": "Addon Name", "reqd": 1},
            {"fieldname": "column_break_1", "fieldtype": "Column Break"},
            {"fieldname": "unit_price", "fieldtype": "Currency", "label": "Unit Price", "reqd": 1},
            {"fieldname": "quantity", "fieldtype": "Int", "label": "Quantity", "default": 1},
            {"fieldname": "total_amount", "fieldtype": "Currency", "label": "Total Amount", "reqd": 1}
        ],
        "permissions": [{"role": "System Manager", "read": 1, "write": 1, "create": 1, "delete": 1}]
    })

def create_booking_form_submission():
    """Create Booking Form Submission DocType"""
    return create_doctype_if_not_exists({
        "doctype": "DocType",
        "name": "BZ Booking Form",
        "module": "BookingZone",
        "custom": 1,
        "fields": [
            {"fieldname": "booking", "fieldtype": "Link", "label": "Booking", "options": "BZ Booking", "reqd": 1},
            {"fieldname": "form_id", "fieldtype": "Data", "label": "Form ID", "reqd": 1},
            {"fieldname": "form_name", "fieldtype": "Data", "label": "Form Name"},
            {"fieldname": "submission_id", "fieldtype": "Data", "label": "Submission ID", "reqd": 1},
            {"fieldname": "jotform_submission_id", "fieldtype": "Data", "label": "JotForm Submission ID"},
            {"fieldname": "column_break_1", "fieldtype": "Column Break"},
            {"fieldname": "form_answers", "fieldtype": "JSON", "label": "Form Answers"},
            {"fieldname": "submitted_at", "fieldtype": "Datetime", "label": "Submitted At"},
            {"fieldname": "is_completed", "fieldtype": "Check", "label": "Is Completed"}
        ],
        "permissions": [{"role": "System Manager", "read": 1, "write": 1, "create": 1, "delete": 1}]
    })

# ============================================================================
# PAYMENT & FINANCIAL
# ============================================================================

def create_payment_transaction():
    """Create Payment Transaction DocType"""
    return create_doctype_if_not_exists({
        "doctype": "DocType",
        "name": "BZ Payment Transaction",
        "module": "BookingZone",
        "custom": 1,
        "naming_rule": "By fieldname",
        "autoname": "field:transaction_id",
        "track_changes": 1,
        "fields": [
            {"fieldname": "transaction_id", "fieldtype": "Data", "label": "Transaction ID", "reqd": 1, "unique": 1, "in_list_view": 1},
            {"fieldname": "booking", "fieldtype": "Link", "label": "Booking", "options": "BZ Booking", "reqd": 1, "in_list_view": 1},
            {"fieldname": "customer", "fieldtype": "Link", "label": "Customer", "options": "BZ Customer"},
            {"fieldname": "outlet", "fieldtype": "Link", "label": "Outlet", "options": "BZ Outlet", "reqd": 1},
            {"fieldname": "section_break_1", "fieldtype": "Section Break", "label": "Transaction Details"},
            {"fieldname": "transaction_type", "fieldtype": "Select", "label": "Transaction Type", "options": "Payment\nRefund\nAdjustment", "reqd": 1},
            {"fieldname": "payment_method", "fieldtype": "Select", "label": "Payment Method", "options": "Card\nCash\nGiftCard\nSplitPayment\nCenterEdge"},
            {"fieldname": "payment_gateway", "fieldtype": "Select", "label": "Payment Gateway", "options": "Stripe\nSquare\nCenterEdge"},
            {"fieldname": "section_break_2", "fieldtype": "Section Break", "label": "Amounts"},
            {"fieldname": "amount", "fieldtype": "Currency", "label": "Amount", "reqd": 1, "in_list_view": 1},
            {"fieldname": "fee_amount", "fieldtype": "Currency", "label": "Fee Amount", "default": 0},
            {"fieldname": "net_amount", "fieldtype": "Currency", "label": "Net Amount"},
            {"fieldname": "section_break_3", "fieldtype": "Section Break", "label": "Gateway Response"},
            {"fieldname": "gateway_transaction_id", "fieldtype": "Data", "label": "Gateway Transaction ID"},
            {"fieldname": "gateway_response", "fieldtype": "JSON", "label": "Gateway Response"},
            {"fieldname": "section_break_4", "fieldtype": "Section Break", "label": "Card Details"},
            {"fieldname": "card_last4", "fieldtype": "Data", "label": "Card Last 4"},
            {"fieldname": "card_brand", "fieldtype": "Data", "label": "Card Brand"},
            {"fieldname": "section_break_5", "fieldtype": "Section Break", "label": "Status"},
            {"fieldname": "transaction_status", "fieldtype": "Select", "label": "Transaction Status", "options": "Pending\nSuccess\nFailed\nRefunded", "default": "Pending", "in_list_view": 1},
            {"fieldname": "failure_reason", "fieldtype": "Text", "label": "Failure Reason"},
            {"fieldname": "column_break_1", "fieldtype": "Column Break"},
            {"fieldname": "transaction_date", "fieldtype": "Datetime", "label": "Transaction Date"},
            {"fieldname": "processed_at", "fieldtype": "Datetime", "label": "Processed At"}
        ],
        "permissions": [{"role": "System Manager", "read": 1, "write": 1, "create": 1, "delete": 1}]
    })

def create_split_payment():
    """Create Split Payment DocType"""
    return create_doctype_if_not_exists({
        "doctype": "DocType",
        "name": "BZ Split Payment",
        "module": "BookingZone",
        "custom": 1,
        "naming_rule": "By fieldname",
        "autoname": "field:split_payment_id",
        "fields": [
            {"fieldname": "split_payment_id", "fieldtype": "Data", "label": "Split Payment ID", "reqd": 1, "unique": 1},
            {"fieldname": "booking", "fieldtype": "Link", "label": "Booking", "options": "BZ Booking", "reqd": 1},
            {"fieldname": "person_name", "fieldtype": "Data", "label": "Person Name", "reqd": 1},
            {"fieldname": "person_email", "fieldtype": "Data", "label": "Person Email", "options": "Email"},
            {"fieldname": "person_phone", "fieldtype": "Data", "label": "Person Phone"},
            {"fieldname": "column_break_1", "fieldtype": "Column Break"},
            {"fieldname": "split_amount", "fieldtype": "Currency", "label": "Split Amount", "reqd": 1},
            {"fieldname": "paid_amount", "fieldtype": "Currency", "label": "Paid Amount", "default": 0},
            {"fieldname": "payment_link", "fieldtype": "Data", "label": "Payment Link"},
            {"fieldname": "payment_link_sent_at", "fieldtype": "Datetime", "label": "Payment Link Sent At"},
            {"fieldname": "payment_status", "fieldtype": "Select", "label": "Payment Status", "options": "Pending\nPaid\nFailed", "default": "Pending"}
        ],
        "permissions": [{"role": "System Manager", "read": 1, "write": 1, "create": 1, "delete": 1}]
    })

def create_manual_adjustment():
    """Create Manual Adjustment DocType"""
    return create_doctype_if_not_exists({
        "doctype": "DocType",
        "name": "BZ Manual Adjustment",
        "module": "BookingZone",
        "custom": 1,
        "naming_rule": "By fieldname",
        "autoname": "field:adjustment_id",
        "fields": [
            {"fieldname": "adjustment_id", "fieldtype": "Data", "label": "Adjustment ID", "reqd": 1, "unique": 1},
            {"fieldname": "booking", "fieldtype": "Link", "label": "Booking", "options": "BZ Booking", "reqd": 1},
            {"fieldname": "adjustment_type", "fieldtype": "Select", "label": "Adjustment Type", "options": "Discount\nFee\nCredit\nDebit", "reqd": 1},
            {"fieldname": "adjustment_reason", "fieldtype": "Data", "label": "Adjustment Reason"},
            {"fieldname": "column_break_1", "fieldtype": "Column Break"},
            {"fieldname": "amount", "fieldtype": "Currency", "label": "Amount", "reqd": 1},
            {"fieldname": "adjusted_by", "fieldtype": "Link", "label": "Adjusted By", "options": "BZ Manager"},
            {"fieldname": "adjusted_at", "fieldtype": "Datetime", "label": "Adjusted At"},
            {"fieldname": "notes", "fieldtype": "Text", "label": "Notes"}
        ],
        "permissions": [{"role": "System Manager", "read": 1, "write": 1, "create": 1, "delete": 1}]
    })

def create_gift_card():
    """Create Gift Card DocType"""
    return create_doctype_if_not_exists({
        "doctype": "DocType",
        "name": "BZ Gift Card",
        "module": "BookingZone",
        "custom": 1,
        "naming_rule": "By fieldname",
        "autoname": "field:gift_card_id",
        "fields": [
            {"fieldname": "gift_card_id", "fieldtype": "Data", "label": "Gift Card ID", "reqd": 1, "unique": 1},
            {"fieldname": "business", "fieldtype": "Link", "label": "Business", "options": "BZ Business", "reqd": 1},
            {"fieldname": "outlet", "fieldtype": "Link", "label": "Outlet", "options": "BZ Outlet"},
            {"fieldname": "card_code", "fieldtype": "Data", "label": "Card Code", "reqd": 1, "unique": 1},
            {"fieldname": "card_pin", "fieldtype": "Data", "label": "Card PIN"},
            {"fieldname": "section_break_1", "fieldtype": "Section Break", "label": "Amounts"},
            {"fieldname": "initial_amount", "fieldtype": "Currency", "label": "Initial Amount", "reqd": 1},
            {"fieldname": "current_balance", "fieldtype": "Currency", "label": "Current Balance", "reqd": 1},
            {"fieldname": "section_break_2", "fieldtype": "Section Break", "label": "Purchase Info"},
            {"fieldname": "purchased_by_customer", "fieldtype": "Link", "label": "Purchased By", "options": "BZ Customer"},
            {"fieldname": "purchase_booking", "fieldtype": "Link", "label": "Purchase Booking", "options": "BZ Booking"},
            {"fieldname": "purchase_date", "fieldtype": "Datetime", "label": "Purchase Date"},
            {"fieldname": "section_break_3", "fieldtype": "Section Break", "label": "Recipient Info"},
            {"fieldname": "recipient_name", "fieldtype": "Data", "label": "Recipient Name"},
            {"fieldname": "recipient_email", "fieldtype": "Data", "label": "Recipient Email", "options": "Email"},
            {"fieldname": "recipient_phone", "fieldtype": "Data", "label": "Recipient Phone"},
            {"fieldname": "section_break_4", "fieldtype": "Section Break", "label": "Validity"},
            {"fieldname": "activation_date", "fieldtype": "Date", "label": "Activation Date"},
            {"fieldname": "expiry_date", "fieldtype": "Date", "label": "Expiry Date"},
            {"fieldname": "card_status", "fieldtype": "Select", "label": "Card Status", "options": "Active\nUsed\nExpired\nCancelled", "default": "Active"},
            {"fieldname": "is_deleted", "fieldtype": "Check", "label": "Is Deleted", "default": 0, "hidden": 1}
        ],
        "permissions": [{"role": "System Manager", "read": 1, "write": 1, "create": 1, "delete": 1}]
    })

def create_gift_card_transaction():
    """Create Gift Card Transaction DocType"""
    return create_doctype_if_not_exists({
        "doctype": "DocType",
        "name": "BZ Gift Card Transaction",
        "module": "BookingZone",
        "custom": 1,
        "fields": [
            {"fieldname": "gift_card", "fieldtype": "Link", "label": "Gift Card", "options": "BZ Gift Card", "reqd": 1},
            {"fieldname": "booking", "fieldtype": "Link", "label": "Booking", "options": "BZ Booking"},
            {"fieldname": "transaction_type", "fieldtype": "Select", "label": "Transaction Type", "options": "Purchase\nRedeem\nRefund", "reqd": 1},
            {"fieldname": "column_break_1", "fieldtype": "Column Break"},
            {"fieldname": "amount", "fieldtype": "Currency", "label": "Amount", "reqd": 1},
            {"fieldname": "balance_before", "fieldtype": "Currency", "label": "Balance Before"},
            {"fieldname": "balance_after", "fieldtype": "Currency", "label": "Balance After"}
        ],
        "permissions": [{"role": "System Manager", "read": 1, "write": 1, "create": 1, "delete": 1}]
    })

def create_promo_code():
    """Create Promo Code DocType"""
    return create_doctype_if_not_exists({
        "doctype": "DocType",
        "name": "BZ Promo Code",
        "module": "BookingZone",
        "custom": 1,
        "naming_rule": "By fieldname",
        "autoname": "field:promo_code_id",
        "fields": [
            {"fieldname": "promo_code_id", "fieldtype": "Data", "label": "Promo Code ID", "reqd": 1, "unique": 1},
            {"fieldname": "business", "fieldtype": "Link", "label": "Business", "options": "BZ Business", "reqd": 1},
            {"fieldname": "promo_code", "fieldtype": "Data", "label": "Promo Code", "reqd": 1, "unique": 1},
            {"fieldname": "promo_name", "fieldtype": "Data", "label": "Promo Name", "reqd": 1},
            {"fieldname": "description", "fieldtype": "Text", "label": "Description"},
            {"fieldname": "section_break_1", "fieldtype": "Section Break", "label": "Discount Configuration"},
            {"fieldname": "discount_type", "fieldtype": "Select", "label": "Discount Type", "options": "Percentage\nFixedAmount", "reqd": 1},
            {"fieldname": "discount_value", "fieldtype": "Float", "label": "Discount Value", "reqd": 1},
            {"fieldname": "max_discount_amount", "fieldtype": "Currency", "label": "Max Discount Amount"},
            {"fieldname": "min_purchase_amount", "fieldtype": "Currency", "label": "Min Purchase Amount"},
            {"fieldname": "section_break_2", "fieldtype": "Section Break", "label": "Usage Limits"},
            {"fieldname": "max_total_uses", "fieldtype": "Int", "label": "Max Total Uses"},
            {"fieldname": "max_uses_per_customer", "fieldtype": "Int", "label": "Max Uses Per Customer", "default": 1},
            {"fieldname": "current_uses", "fieldtype": "Int", "label": "Current Uses", "default": 0, "read_only": 1},
            {"fieldname": "section_break_3", "fieldtype": "Section Break", "label": "Validity"},
            {"fieldname": "valid_from", "fieldtype": "Date", "label": "Valid From"},
            {"fieldname": "valid_to", "fieldtype": "Date", "label": "Valid To"},
            {"fieldname": "section_break_4", "fieldtype": "Section Break", "label": "Applicability"},
            {"fieldname": "applicable_outlets", "fieldtype": "JSON", "label": "Applicable Outlets"},
            {"fieldname": "applicable_service_items", "fieldtype": "JSON", "label": "Applicable Service Items"},
            {"fieldname": "applicable_days", "fieldtype": "JSON", "label": "Applicable Days"},
            {"fieldname": "status", "fieldtype": "Select", "label": "Status", "options": "Active\nInactive\nExpired", "default": "Active"},
            {"fieldname": "is_deleted", "fieldtype": "Check", "label": "Is Deleted", "default": 0, "hidden": 1}
        ],
        "permissions": [{"role": "System Manager", "read": 1, "write": 1, "create": 1, "delete": 1}]
    })

def create_promo_code_usage():
    """Create Promo Code Usage DocType"""
    return create_doctype_if_not_exists({
        "doctype": "DocType",
        "name": "BZ Promo Code Usage",
        "module": "BookingZone",
        "custom": 1,
        "fields": [
            {"fieldname": "promo_code", "fieldtype": "Link", "label": "Promo Code", "options": "BZ Promo Code", "reqd": 1},
            {"fieldname": "booking", "fieldtype": "Link", "label": "Booking", "options": "BZ Booking", "reqd": 1},
            {"fieldname": "customer", "fieldtype": "Link", "label": "Customer", "options": "BZ Customer"},
            {"fieldname": "column_break_1", "fieldtype": "Column Break"},
            {"fieldname": "discount_amount", "fieldtype": "Currency", "label": "Discount Amount", "reqd": 1},
            {"fieldname": "used_at", "fieldtype": "Datetime", "label": "Used At"}
        ],
        "permissions": [{"role": "System Manager", "read": 1, "write": 1, "create": 1, "delete": 1}]
    })

# ============================================================================
# MARKETING
# ============================================================================

def create_tag():
    """Create Tag DocType"""
    return create_doctype_if_not_exists({
        "doctype": "DocType",
        "name": "BZ Tag",
        "module": "BookingZone",
        "custom": 1,
        "naming_rule": "By fieldname",
        "autoname": "field:tag_id",
        "fields": [
            {"fieldname": "tag_id", "fieldtype": "Data", "label": "Tag ID", "reqd": 1, "unique": 1},
            {"fieldname": "business", "fieldtype": "Link", "label": "Business", "options": "BZ Business", "reqd": 1},
            {"fieldname": "outlet", "fieldtype": "Link", "label": "Outlet", "options": "BZ Outlet"},
            {"fieldname": "tag_name", "fieldtype": "Data", "label": "Tag Name", "reqd": 1},
            {"fieldname": "tag_type", "fieldtype": "Select", "label": "Tag Type", "options": "ServiceTag\nDealTag\nAddonTag"},
            {"fieldname": "column_break_1", "fieldtype": "Column Break"},
            {"fieldname": "description", "fieldtype": "Text", "label": "Description"},
            {"fieldname": "icon", "fieldtype": "Data", "label": "Icon"},
            {"fieldname": "color", "fieldtype": "Data", "label": "Color"},
            {"fieldname": "sort_order", "fieldtype": "Int", "label": "Sort Order", "default": 0},
            {"fieldname": "status", "fieldtype": "Select", "label": "Status", "options": "Active\nInactive", "default": "Active"},
            {"fieldname": "is_deleted", "fieldtype": "Check", "label": "Is Deleted", "default": 0, "hidden": 1}
        ],
        "permissions": [{"role": "System Manager", "read": 1, "write": 1, "create": 1, "delete": 1}]
    })

def create_service_item_tag():
    """Create Service Item Tag Association DocType"""
    return create_doctype_if_not_exists({
        "doctype": "DocType",
        "name": "BZ Service Item Tag",
        "module": "BookingZone",
        "custom": 1,
        "fields": [
            {"fieldname": "service_item", "fieldtype": "Link", "label": "Service Item", "options": "BZ Service Item", "reqd": 1},
            {"fieldname": "tag", "fieldtype": "Link", "label": "Tag", "options": "BZ Tag", "reqd": 1}
        ],
        "permissions": [{"role": "System Manager", "read": 1, "write": 1, "create": 1, "delete": 1}]
    })

def create_deal():
    """Create Deal DocType"""
    return create_doctype_if_not_exists({
        "doctype": "DocType",
        "name": "BZ Deal",
        "module": "BookingZone",
        "custom": 1,
        "naming_rule": "By fieldname",
        "autoname": "field:deal_id",
        "fields": [
            {"fieldname": "deal_id", "fieldtype": "Data", "label": "Deal ID", "reqd": 1, "unique": 1},
            {"fieldname": "outlet", "fieldtype": "Link", "label": "Outlet", "options": "BZ Outlet", "reqd": 1},
            {"fieldname": "deal_name", "fieldtype": "Data", "label": "Deal Name", "reqd": 1},
            {"fieldname": "description", "fieldtype": "Text", "label": "Description"},
            {"fieldname": "deal_type", "fieldtype": "Select", "label": "Deal Type", "options": "Bundle\nBOGO\nDiscount"},
            {"fieldname": "column_break_1", "fieldtype": "Column Break"},
            {"fieldname": "deal_config", "fieldtype": "JSON", "label": "Deal Config"},
            {"fieldname": "included_items", "fieldtype": "JSON", "label": "Included Items"},
            {"fieldname": "section_break_1", "fieldtype": "Section Break", "label": "Pricing"},
            {"fieldname": "deal_price", "fieldtype": "Currency", "label": "Deal Price"},
            {"fieldname": "original_price", "fieldtype": "Currency", "label": "Original Price"},
            {"fieldname": "discount_percentage", "fieldtype": "Float", "label": "Discount %"},
            {"fieldname": "section_break_2", "fieldtype": "Section Break", "label": "Validity"},
            {"fieldname": "valid_from", "fieldtype": "Date", "label": "Valid From"},
            {"fieldname": "valid_to", "fieldtype": "Date", "label": "Valid To"},
            {"fieldname": "status", "fieldtype": "Select", "label": "Status", "options": "Active\nInactive", "default": "Active"},
            {"fieldname": "is_deleted", "fieldtype": "Check", "label": "Is Deleted", "default": 0, "hidden": 1}
        ],
        "permissions": [{"role": "System Manager", "read": 1, "write": 1, "create": 1, "delete": 1}]
    })

def create_email_template():
    """Create Email Template DocType"""
    return create_doctype_if_not_exists({
        "doctype": "DocType",
        "name": "BZ Email Template",
        "module": "BookingZone",
        "custom": 1,
        "naming_rule": "By fieldname",
        "autoname": "field:template_id",
        "fields": [
            {"fieldname": "template_id", "fieldtype": "Data", "label": "Template ID", "reqd": 1, "unique": 1},
            {"fieldname": "business", "fieldtype": "Link", "label": "Business", "options": "BZ Business", "reqd": 1},
            {"fieldname": "outlet", "fieldtype": "Link", "label": "Outlet", "options": "BZ Outlet"},
            {"fieldname": "template_name", "fieldtype": "Data", "label": "Template Name", "reqd": 1},
            {"fieldname": "template_type", "fieldtype": "Select", "label": "Template Type", "options": "BookingConfirmation\nReminder\nCancellation\nPaymentReceipt\nPromotion", "reqd": 1},
            {"fieldname": "section_break_1", "fieldtype": "Section Break", "label": "Email Content"},
            {"fieldname": "subject", "fieldtype": "Data", "label": "Subject", "reqd": 1},
            {"fieldname": "html_content", "fieldtype": "Text Editor", "label": "HTML Content", "reqd": 1},
            {"fieldname": "available_variables", "fieldtype": "JSON", "label": "Available Variables"},
            {"fieldname": "is_active", "fieldtype": "Check", "label": "Is Active", "default": 1}
        ],
        "permissions": [{"role": "System Manager", "read": 1, "write": 1, "create": 1, "delete": 1}]
    })

# ============================================================================
# INTEGRATION & SYSTEM
# ============================================================================

def create_notification_log():
    """Create Notification Log DocType"""
    return create_doctype_if_not_exists({
        "doctype": "DocType",
        "name": "BZ Notification Log",
        "module": "BookingZone",
        "custom": 1,
        "fields": [
            {"fieldname": "booking", "fieldtype": "Link", "label": "Booking", "options": "BZ Booking"},
            {"fieldname": "customer", "fieldtype": "Link", "label": "Customer", "options": "BZ Customer"},
            {"fieldname": "notification_type", "fieldtype": "Select", "label": "Notification Type", "options": "Email\nSMS\nPush", "reqd": 1},
            {"fieldname": "recipient", "fieldtype": "Data", "label": "Recipient", "reqd": 1},
            {"fieldname": "section_break_1", "fieldtype": "Section Break"},
            {"fieldname": "subject", "fieldtype": "Data", "label": "Subject"},
            {"fieldname": "content", "fieldtype": "Text", "label": "Content"},
            {"fieldname": "section_break_2", "fieldtype": "Section Break", "label": "Status"},
            {"fieldname": "sent_status", "fieldtype": "Select", "label": "Sent Status", "options": "Pending\nSent\nFailed", "default": "Pending"},
            {"fieldname": "sent_at", "fieldtype": "Datetime", "label": "Sent At"},
            {"fieldname": "failure_reason", "fieldtype": "Text", "label": "Failure Reason"},
            {"fieldname": "column_break_1", "fieldtype": "Column Break"},
            {"fieldname": "provider", "fieldtype": "Select", "label": "Provider", "options": "SES\nSNS\nTwilio"},
            {"fieldname": "provider_message_id", "fieldtype": "Data", "label": "Provider Message ID"}
        ],
        "permissions": [{"role": "System Manager", "read": 1, "write": 1, "create": 1, "delete": 1}]
    })

def create_queue_job():
    """Create Queue Job DocType"""
    return create_doctype_if_not_exists({
        "doctype": "DocType",
        "name": "BZ Queue Job",
        "module": "BookingZone",
        "custom": 1,
        "naming_rule": "By fieldname",
        "autoname": "field:job_id",
        "fields": [
            {"fieldname": "job_id", "fieldtype": "Data", "label": "Job ID", "reqd": 1, "unique": 1},
            {"fieldname": "queue_name", "fieldtype": "Select", "label": "Queue Name", "options": "email\nsms\njotform\nmigration\nunlock", "reqd": 1},
            {"fieldname": "job_type", "fieldtype": "Data", "label": "Job Type", "reqd": 1},
            {"fieldname": "payload", "fieldtype": "JSON", "label": "Payload", "reqd": 1},
            {"fieldname": "section_break_1", "fieldtype": "Section Break", "label": "Status"},
            {"fieldname": "job_status", "fieldtype": "Select", "label": "Job Status", "options": "Pending\nProcessing\nCompleted\nFailed", "default": "Pending"},
            {"fieldname": "attempts", "fieldtype": "Int", "label": "Attempts", "default": 0},
            {"fieldname": "max_attempts", "fieldtype": "Int", "label": "Max Attempts", "default": 3},
            {"fieldname": "section_break_2", "fieldtype": "Section Break", "label": "Timing"},
            {"fieldname": "scheduled_at", "fieldtype": "Datetime", "label": "Scheduled At"},
            {"fieldname": "started_at", "fieldtype": "Datetime", "label": "Started At"},
            {"fieldname": "completed_at", "fieldtype": "Datetime", "label": "Completed At"},
            {"fieldname": "error_message", "fieldtype": "Text", "label": "Error Message"}
        ],
        "permissions": [{"role": "System Manager", "read": 1, "write": 1, "create": 1, "delete": 1}]
    })

def create_plugin_configuration():
    """Create Plugin Configuration DocType"""
    return create_doctype_if_not_exists({
        "doctype": "DocType",
        "name": "BZ Plugin Config",
        "module": "BookingZone",
        "custom": 1,
        "fields": [
            {"fieldname": "outlet", "fieldtype": "Link", "label": "Outlet", "options": "BZ Outlet", "reqd": 1},
            {"fieldname": "plugin_name", "fieldtype": "Data", "label": "Plugin Name", "reqd": 1},
            {"fieldname": "plugin_type", "fieldtype": "Select", "label": "Plugin Type", "options": "Payment\nCRM\nAnalytics\nPOS"},
            {"fieldname": "section_break_1", "fieldtype": "Section Break", "label": "Configuration"},
            {"fieldname": "plugin_config", "fieldtype": "JSON", "label": "Plugin Config", "reqd": 1},
            {"fieldname": "api_key", "fieldtype": "Password", "label": "API Key"},
            {"fieldname": "api_secret", "fieldtype": "Password", "label": "API Secret"},
            {"fieldname": "webhook_url", "fieldtype": "Data", "label": "Webhook URL"},
            {"fieldname": "is_enabled", "fieldtype": "Check", "label": "Is Enabled", "default": 1}
        ],
        "permissions": [{"role": "System Manager", "read": 1, "write": 1, "create": 1, "delete": 1}]
    })

# ============================================================================
# MAIN EXECUTION
# ============================================================================

def run_all():
    """Run all DocType creation functions"""
    print("="*70)
    print("BookingZone Complete DocType Setup")
    print("Creating all 35 DocTypes matching NestJS application")
    print("="*70)
    
    doctypes_created = 0
    doctypes_skipped = 0
    
    functions = [
        # Core Business (5)
        ("Core Business Entities", [
            create_business_group,
            create_service_category,
        ]),
        # User Management (5)
        ("User Management", [
            create_manager,
            create_manager_outlet,
            create_customer_favorite,
            create_membership_plan,
            create_customer_membership,
        ]),
        # Venue & Resource (6)
        ("Venue & Resource Management", [
            create_service_item,
            create_service_item_schedule,
            create_venue,
            create_venue_resource,
            create_resource_block,
        ]),
        # Booking System (5)
        ("Booking System", [
            create_booking,
            create_booking_item,
            create_booking_availability,
            create_booking_addon,
            create_booking_form_submission,
        ]),
        # Payment & Financial (7)
        ("Payment & Financial", [
            create_payment_transaction,
            create_split_payment,
            create_manual_adjustment,
            create_gift_card,
            create_gift_card_transaction,
            create_promo_code,
            create_promo_code_usage,
        ]),
        # Marketing (5)
        ("Marketing & Tags", [
            create_tag,
            create_service_item_tag,
            create_deal,
            create_email_template,
        ]),
        # Integration (3)
        ("Integration & System", [
            create_notification_log,
            create_queue_job,
            create_plugin_configuration,
        ]),
    ]
    
    try:
        for category, funcs in functions:
            print(f"\n{category}:")
            for func in funcs:
                if func():
                    doctypes_created += 1
                else:
                    doctypes_skipped += 1
        
        print("\n" + "="*70)
        print("DocType Creation Summary")
        print("="*70)
        print(f"✓ Created: {doctypes_created} DocTypes")
        print(f"○ Skipped (already exist): {doctypes_skipped} DocTypes")
        print(f"Total: {doctypes_created + doctypes_skipped + 3} DocTypes")  # +3 for initial ones
        print("="*70)
        print("\n✅ All DocTypes created successfully!")
        print("\nNext steps:")
        print("1. Visit http://bzfrappe.localhost:8000")
        print("2. Login with: Administrator / admin123")
        print("3. Search for 'BZ' to see all BookingZone DocTypes")
        print("4. Start creating records!")
        
    except Exception as e:
        print(f"\n❌ Error during DocType creation: {str(e)}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    run_all()

