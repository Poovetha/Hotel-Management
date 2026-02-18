# Copyright (c) 2026, Hotel_management and contributors
# For license information, please see license.txt

import frappe
from frappe.utils import getdate

def execute(filters=None):
    columns = get_columns()
    data = get_data(filters)
    return columns, data


def get_columns():
    return [
        {"label": "Membership ID", "fieldname": "name", "fieldtype": "Link", "options": "Membership", "width": 140},
        {"label": "Member Name", "fieldname": "member_name", "fieldtype": "Data", "width": 160},
        {"label": "Email", "fieldname": "email", "fieldtype": "Data", "width": 180},
        {"label": "Plan", "fieldname": "plan", "width": 100},
        {"label": "Amount", "fieldname": "amount", "fieldtype": "Currency", "width": 100},
        {"label": "Reward Points", "fieldname": "reward_points", "width": 120},
        {"label": "Start Date", "fieldname": "start_date", "fieldtype": "Datetime", "width": 150},
        {"label": "End Date", "fieldname": "end_date", "fieldtype": "Datetime", "width": 150},
        {"label": "Status", "fieldname": "status", "width": 100},
        {"label": "Paid", "fieldname": "paid", "fieldtype": "Check", "width": 80},
    ]


def get_data(filters):
    conditions = ""

    if filters.get("member_name"):
        conditions += " AND member_name = %(member_name)s"

    if filters.get("plan"):
        conditions += " AND plan = %(plan)s"

    if filters.get("status"):
        conditions += " AND status = %(status)s"

    if filters.get("from_date"):
        conditions += " AND start_date >= %(from_date)s"

    if filters.get("to_date"):
        conditions += " AND end_date <= %(to_date)s"

    if filters.get("paid"):
        if filters.get("paid") == "Paid":
            conditions += " AND paid = 1"
        else:
            conditions += " AND paid = 0"

    return frappe.db.sql(f"""
        SELECT
            name,
            member_name,
            email,
            plan,
            amount,
            reward_points,
            start_date,
            end_date,
            status,
            paid
        FROM `tabMembership`
        WHERE 1=1 {conditions}
        ORDER BY start_date DESC
    """, filters, as_dict=1)

