# Copyright (c) 2026, Hotel_management and contributors
# For license information, please see license.txt

import frappe

def execute(filters=None):
    columns = get_columns()
    data = get_data(filters)
    return columns, data


def get_columns():
    return [
        {"label": "Payment ID", "fieldname": "name", "fieldtype": "Link", "options": "Payment", "width": 140},
        {"label": "Purpose", "fieldname": "purpose", "width": 120},
        {"label": "Member", "fieldname": "member", "width": 160},
        {"label": "Email", "fieldname": "email", "width": 180},
        {"label": "Plan", "fieldname": "plan", "width": 100},
        {"label": "Room Type", "fieldname": "room_type", "width": 120},
        {"label": "Room No", "fieldname": "room_number", "width": 100},
        {"label": "Floor", "fieldname": "floor", "width": 100},
        {"label": "Amount", "fieldname": "amount", "fieldtype": "Currency", "width": 100},
        {"label": "Validity", "fieldname": "validity", "width": 90},
        {"label": "Cancellation", "fieldname": "cancellation", "width": 110},
        {"label": "Date", "fieldname": "creation", "fieldtype": "Datetime", "width": 150},
    ]

def get_data(filters):
    conditions = ""

    if filters.get("purpose"):
        conditions += " AND purpose = %(purpose)s"

    if filters.get("member"):
        conditions += " AND member = %(member)s"

    if filters.get("from_date"):
        conditions += " AND creation >= %(from_date)s"

    if filters.get("to_date"):
        conditions += " AND creation <= %(to_date)s"
        
    return frappe.db.sql(f"""
        SELECT
            name,
            purpose,
            member,
            email,
            plan,
            room_type,
            room_number,
            floor,
            amount,
            validity,
            cancellation,
            creation
        FROM `tabPayment`
        WHERE docstatus = 1 {conditions}
        ORDER BY creation DESC
    """, filters, as_dict=1)

