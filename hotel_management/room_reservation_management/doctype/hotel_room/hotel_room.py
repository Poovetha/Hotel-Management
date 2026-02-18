# Copyright (c) 2026, Hotel_management and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class HotelRoom(Document):
	pass

@frappe.whitelist()
def demo(number):
	frappe.msgprint("Success")
	dummy = frappe.db.get_all("Facilities",filters={"parent": number},fields=["facilities"] )
	return dummy



