# Copyright (c) 2026, Hotel_management and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class Payment(Document):
	def validate(self):
		if self.purpose == "Reservation":
			doc = frappe.db.get_value("Membership",{'member_name':self.member_name},"reward_points")
			offer = (doc / 100) * self.price
			frappe.msgprint(f"The offer applicable for {doc} in price is {offer}")
			final = self.price - offer
			self.price = final


