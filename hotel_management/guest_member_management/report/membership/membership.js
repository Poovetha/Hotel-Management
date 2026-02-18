// Copyright (c) 2026, Hotel_management and contributors
// For license information, please see license.txt

frappe.query_reports["Membership"] = {
    filters: [

        {
            fieldname: "member_name",
            label: "Member Name",
            fieldtype: "Data"
        },
        {
            fieldname: "plan",
            label: "Plan",
            fieldtype: "Select",
            options: "\nBasic\nGold\nPlatinum"
        },
        {
            fieldname: "status",
            label: "Status",
            fieldtype: "Select",
            options: "\nActive\nExpired"
        },
        {
            fieldname: "paid",
            label: "Payment Status",
            fieldtype: "Select",
            options: "\nPaid\nUnpaid"
        },
        {
            fieldname: "from_date",
            label: "Start From",
            fieldtype: "Date"
        },
        {
            fieldname: "to_date",
            label: "End Before",
            fieldtype: "Date"
        }

    ]
};
