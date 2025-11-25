#!/usr/bin/env python3
"""
BookingZone DocType Setup Script
Creates all DocTypes matching the NestJS application structure
"""

import frappe
from frappe.custom.doctype.custom_field.custom_field import create_custom_fields

def create_business_doctype():
    """Create Business DocType"""
    if frappe.db.exists("DocType", "BZ Business"):
        print("✓ BZ Business already exists")
        return
    
    doc = frappe.get_doc({
        "doctype": "DocType",
        "name": "BZ Business",
        "module": "BookingZone",
        "custom": 1,
        "is_submittable": 0,
        "is_tree": 0,
        "editable_grid": 1,
        "track_changes": 1,
        "naming_rule": "By fieldname",
        "autoname": "field:business_id",
        "fields": [
            # Basic Information
            {
                "fieldname": "business_id",
                "fieldtype": "Data",
                "label": "Business ID",
                "reqd": 1,
                "unique": 1,
                "in_list_view": 1
            },
            {
                "fieldname": "business_name",
                "fieldtype": "Data",
                "label": "Business Name",
                "reqd": 1,
                "in_list_view": 1
            },
            {
                "fieldname": "email",
                "fieldtype": "Data",
                "label": "Email",
                "options": "Email",
                "reqd": 1
            },
            {
                "fieldname": "phone",
                "fieldtype": "Data",
                "label": "Phone"
            },
            {
                "fieldname": "column_break_1",
                "fieldtype": "Column Break"
            },
            # Address Section
            {
                "fieldname": "address_section",
                "fieldtype": "Section Break",
                "label": "Address"
            },
            {
                "fieldname": "address_line1",
                "fieldtype": "Data",
                "label": "Address Line 1"
            },
            {
                "fieldname": "address_line2",
                "fieldtype": "Data",
                "label": "Address Line 2"
            },
            {
                "fieldname": "city",
                "fieldtype": "Data",
                "label": "City"
            },
            {
                "fieldname": "state",
                "fieldtype": "Data",
                "label": "State"
            },
            {
                "fieldname": "column_break_2",
                "fieldtype": "Column Break"
            },
            {
                "fieldname": "country",
                "fieldtype": "Link",
                "label": "Country",
                "options": "Country",
                "default": "United States"
            },
            {
                "fieldname": "postal_code",
                "fieldtype": "Data",
                "label": "Postal Code"
            },
            {
                "fieldname": "timezone",
                "fieldtype": "Data",
                "label": "Timezone",
                "default": "America/New_York"
            },
            {
                "fieldname": "currency",
                "fieldtype": "Link",
                "label": "Currency",
                "options": "Currency",
                "default": "USD"
            },
            # Configuration Section
            {
                "fieldname": "configuration_section",
                "fieldtype": "Section Break",
                "label": "Configuration"
            },
            {
                "fieldname": "logo_url",
                "fieldtype": "Data",
                "label": "Logo URL"
            },
            {
                "fieldname": "website",
                "fieldtype": "Data",
                "label": "Website"
            },
            {
                "fieldname": "tax_rate",
                "fieldtype": "Float",
                "label": "Tax Rate (%)",
                "default": 0
            },
            {
                "fieldname": "tax_enabled",
                "fieldtype": "Check",
                "label": "Tax Enabled",
                "default": 0
            },
            {
                "fieldname": "column_break_3",
                "fieldtype": "Column Break"
            },
            {
                "fieldname": "business_settings",
                "fieldtype": "JSON",
                "label": "Business Settings"
            },
            {
                "fieldname": "payment_settings",
                "fieldtype": "JSON",
                "label": "Payment Settings"
            },
            {
                "fieldname": "notification_settings",
                "fieldtype": "JSON",
                "label": "Notification Settings"
            },
            # Subscription Section
            {
                "fieldname": "subscription_section",
                "fieldtype": "Section Break",
                "label": "Subscription"
            },
            {
                "fieldname": "subscription_plan",
                "fieldtype": "Data",
                "label": "Subscription Plan"
            },
            {
                "fieldname": "subscription_status",
                "fieldtype": "Select",
                "label": "Subscription Status",
                "options": "Active\nExpired\nCancelled\nTrial"
            },
            {
                "fieldname": "column_break_4",
                "fieldtype": "Column Break"
            },
            {
                "fieldname": "subscription_start_date",
                "fieldtype": "Date",
                "label": "Subscription Start Date"
            },
            {
                "fieldname": "subscription_end_date",
                "fieldtype": "Date",
                "label": "Subscription End Date"
            },
            # Status
            {
                "fieldname": "status_section",
                "fieldtype": "Section Break",
                "label": "Status"
            },
            {
                "fieldname": "status",
                "fieldtype": "Select",
                "label": "Status",
                "options": "Active\nInactive\nSuspended",
                "default": "Active",
                "in_list_view": 1
            },
            {
                "fieldname": "is_deleted",
                "fieldtype": "Check",
                "label": "Is Deleted",
                "default": 0,
                "hidden": 1
            }
        ],
        "permissions": [
            {
                "role": "System Manager",
                "read": 1,
                "write": 1,
                "create": 1,
                "delete": 1
            }
        ]
    })
    
    doc.insert()
    frappe.db.commit()
    print("✓ Created BZ Business DocType")

def create_outlet_doctype():
    """Create Outlet DocType"""
    if frappe.db.exists("DocType", "BZ Outlet"):
        print("✓ BZ Outlet already exists")
        return
        
    doc = frappe.get_doc({
        "doctype": "DocType",
        "name": "BZ Outlet",
        "module": "BookingZone",
        "custom": 1,
        "naming_rule": "By fieldname",
        "autoname": "field:outlet_id",
        "track_changes": 1,
        "fields": [
            {
                "fieldname": "outlet_id",
                "fieldtype": "Data",
                "label": "Outlet ID",
                "reqd": 1,
                "unique": 1
            },
            {
                "fieldname": "business",
                "fieldtype": "Link",
                "label": "Business",
                "options": "BZ Business",
                "reqd": 1,
                "in_list_view": 1
            },
            {
                "fieldname": "outlet_name",
                "fieldtype": "Data",
                "label": "Outlet Name",
                "reqd": 1,
                "in_list_view": 1
            },
            {
                "fieldname": "outlet_code",
                "fieldtype": "Data",
                "label": "Outlet Code"
            },
            {
                "fieldname": "column_break_1",
                "fieldtype": "Column Break"
            },
            {
                "fieldname": "email",
                "fieldtype": "Data",
                "label": "Email",
                "options": "Email"
            },
            {
                "fieldname": "phone",
                "fieldtype": "Data",
                "label": "Phone"
            },
            # Address
            {
                "fieldname": "address_section",
                "fieldtype": "Section Break",
                "label": "Address"
            },
            {
                "fieldname": "address_line1",
                "fieldtype": "Data",
                "label": "Address Line 1"
            },
            {
                "fieldname": "address_line2",
                "fieldtype": "Data",
                "label": "Address Line 2"
            },
            {
                "fieldname": "city",
                "fieldtype": "Data",
                "label": "City"
            },
            {
                "fieldname": "state",
                "fieldtype": "Data",
                "label": "State"
            },
            {
                "fieldname": "column_break_2",
                "fieldtype": "Column Break"
            },
            {
                "fieldname": "country",
                "fieldtype": "Link",
                "label": "Country",
                "options": "Country",
                "default": "United States"
            },
            {
                "fieldname": "postal_code",
                "fieldtype": "Data",
                "label": "Postal Code"
            },
            {
                "fieldname": "latitude",
                "fieldtype": "Float",
                "label": "Latitude",
                "precision": 8
            },
            {
                "fieldname": "longitude",
                "fieldtype": "Float",
                "label": "Longitude",
                "precision": 8
            },
            # Configuration
            {
                "fieldname": "configuration_section",
                "fieldtype": "Section Break",
                "label": "Configuration"
            },
            {
                "fieldname": "timezone",
                "fieldtype": "Data",
                "label": "Timezone"
            },
            {
                "fieldname": "currency",
                "fieldtype": "Link",
                "label": "Currency",
                "options": "Currency"
            },
            {
                "fieldname": "tax_rate",
                "fieldtype": "Float",
                "label": "Tax Rate (%)"
            },
            {
                "fieldname": "column_break_3",
                "fieldtype": "Column Break"
            },
            {
                "fieldname": "operating_hours",
                "fieldtype": "JSON",
                "label": "Operating Hours"
            },
            {
                "fieldname": "outlet_settings",
                "fieldtype": "JSON",
                "label": "Outlet Settings"
            },
            {
                "fieldname": "booking_settings",
                "fieldtype": "JSON",
                "label": "Booking Settings"
            },
            # Integration
            {
                "fieldname": "integration_section",
                "fieldtype": "Section Break",
                "label": "Integration"
            },
            {
                "fieldname": "center_edge_vendor_id",
                "fieldtype": "Data",
                "label": "Center Edge Vendor ID"
            },
            {
                "fieldname": "jotform_api_key",
                "fieldtype": "Data",
                "label": "JotForm API Key"
            },
            # Status
            {
                "fieldname": "status_section",
                "fieldtype": "Section Break",
                "label": "Status"
            },
            {
                "fieldname": "status",
                "fieldtype": "Select",
                "label": "Status",
                "options": "Active\nInactive",
                "default": "Active",
                "in_list_view": 1
            },
            {
                "fieldname": "is_online_booking_enabled",
                "fieldtype": "Check",
                "label": "Online Booking Enabled",
                "default": 1
            },
            {
                "fieldname": "column_break_4",
                "fieldtype": "Column Break"
            },
            {
                "fieldname": "is_walk_in_enabled",
                "fieldtype": "Check",
                "label": "Walk-in Enabled",
                "default": 1
            },
            {
                "fieldname": "is_deleted",
                "fieldtype": "Check",
                "label": "Is Deleted",
                "default": 0,
                "hidden": 1
            }
        ],
        "permissions": [
            {
                "role": "System Manager",
                "read": 1,
                "write": 1,
                "create": 1,
                "delete": 1
            }
        ]
    })
    
    doc.insert()
    frappe.db.commit()
    print("✓ Created BZ Outlet DocType")

def create_customer_doctype():
    """Create Customer DocType"""
    if frappe.db.exists("DocType", "BZ Customer"):
        print("✓ BZ Customer already exists")
        return
        
    doc = frappe.get_doc({
        "doctype": "DocType",
        "name": "BZ Customer",
        "module": "BookingZone",
        "custom": 1,
        "naming_rule": "By fieldname",
        "autoname": "field:customer_id",
        "track_changes": 1,
        "fields": [
            {
                "fieldname": "customer_id",
                "fieldtype": "Data",
                "label": "Customer ID",
                "reqd": 1,
                "unique": 1
            },
            {
                "fieldname": "first_name",
                "fieldtype": "Data",
                "label": "First Name",
                "in_list_view": 1
            },
            {
                "fieldname": "last_name",
                "fieldtype": "Data",
                "label": "Last Name",
                "in_list_view": 1
            },
            {
                "fieldname": "email",
                "fieldtype": "Data",
                "label": "Email",
                "options": "Email",
                "reqd": 1,
                "unique": 1,
                "in_list_view": 1
            },
            {
                "fieldname": "column_break_1",
                "fieldtype": "Column Break"
            },
            {
                "fieldname": "phone",
                "fieldtype": "Data",
                "label": "Phone"
            },
            {
                "fieldname": "phone_prefix",
                "fieldtype": "Data",
                "label": "Phone Prefix",
                "default": "+1"
            },
            {
                "fieldname": "date_of_birth",
                "fieldtype": "Date",
                "label": "Date of Birth"
            },
            # Authentication
            {
                "fieldname": "authentication_section",
                "fieldtype": "Section Break",
                "label": "Authentication"
            },
            {
                "fieldname": "cognito_user_id",
                "fieldtype": "Data",
                "label": "Cognito User ID"
            },
            {
                "fieldname": "provider",
                "fieldtype": "Select",
                "label": "Provider",
                "options": "cognito\nfacebook\ngoogle\nguest",
                "default": "cognito"
            },
            # Address
            {
                "fieldname": "address_section",
                "fieldtype": "Section Break",
                "label": "Address"
            },
            {
                "fieldname": "address_line1",
                "fieldtype": "Data",
                "label": "Address Line 1"
            },
            {
                "fieldname": "address_line2",
                "fieldtype": "Data",
                "label": "Address Line 2"
            },
            {
                "fieldname": "city",
                "fieldtype": "Data",
                "label": "City"
            },
            {
                "fieldname": "column_break_2",
                "fieldtype": "Column Break"
            },
            {
                "fieldname": "state",
                "fieldtype": "Data",
                "label": "State"
            },
            {
                "fieldname": "country",
                "fieldtype": "Link",
                "label": "Country",
                "options": "Country"
            },
            {
                "fieldname": "postal_code",
                "fieldtype": "Data",
                "label": "Postal Code"
            },
            # Emergency Contact
            {
                "fieldname": "emergency_section",
                "fieldtype": "Section Break",
                "label": "Emergency Contact"
            },
            {
                "fieldname": "emergency_contact_name",
                "fieldtype": "Data",
                "label": "Emergency Contact Name"
            },
            {
                "fieldname": "emergency_contact_phone",
                "fieldtype": "Data",
                "label": "Emergency Contact Phone"
            },
            # Preferences
            {
                "fieldname": "preferences_section",
                "fieldtype": "Section Break",
                "label": "Preferences"
            },
            {
                "fieldname": "preferred_language",
                "fieldtype": "Data",
                "label": "Preferred Language",
                "default": "en"
            },
            {
                "fieldname": "timezone",
                "fieldtype": "Data",
                "label": "Timezone"
            },
            {
                "fieldname": "email_opt_in",
                "fieldtype": "Check",
                "label": "Email Opt-in",
                "default": 1
            },
            {
                "fieldname": "sms_opt_in",
                "fieldtype": "Check",
                "label": "SMS Opt-in",
                "default": 1
            },
            # Status
            {
                "fieldname": "status_section",
                "fieldtype": "Section Break",
                "label": "Status"
            },
            {
                "fieldname": "customer_type",
                "fieldtype": "Select",
                "label": "Customer Type",
                "options": "Regular\nGuest\nMember",
                "default": "Regular"
            },
            {
                "fieldname": "status",
                "fieldtype": "Select",
                "label": "Status",
                "options": "Active\nInactive",
                "default": "Active",
                "in_list_view": 1
            },
            {
                "fieldname": "column_break_3",
                "fieldtype": "Column Break"
            },
            {
                "fieldname": "is_verified",
                "fieldtype": "Check",
                "label": "Is Verified",
                "default": 0
            },
            {
                "fieldname": "is_deleted",
                "fieldtype": "Check",
                "label": "Is Deleted",
                "default": 0,
                "hidden": 1
            }
        ],
        "permissions": [
            {
                "role": "System Manager",
                "read": 1,
                "write": 1,
                "create": 1,
                "delete": 1
            }
        ]
    })
    
    doc.insert()
    frappe.db.commit()
    print("✓ Created BZ Customer DocType")

# Continue with more DocTypes...
def run_all():
    """Run all DocType creation functions"""
    print("="*60)
    print("Creating BookingZone DocTypes")
    print("="*60)
    
    try:
        create_business_doctype()
        create_outlet_doctype()
        create_customer_doctype()
        # More DocTypes will be added below
        
        print("\n" + "="*60)
        print("DocType creation completed successfully!")
        print("="*60)
        
    except Exception as e:
        print(f"\n❌ Error: {str(e)}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    run_all()

