// Copyright (c) 2026, Hotel_management and contributors
// For license information, please see license.txt

frappe.query_reports["Payment"] = {
    filters: [

        {
            fieldname: "purpose",
            label: "Purpose",
            fieldtype: "Select",
            options: "\nMembership\nReservation"
        },
        {
            fieldname: "member",
            label: "Member",
            fieldtype: "Data"
        },
        {
            fieldname: "from_date",
            label: "From Date",
            fieldtype: "Date"
        },
        {
            fieldname: "to_date",
            label: "To Date",
            fieldtype: "Date"
        }

    ]
};

