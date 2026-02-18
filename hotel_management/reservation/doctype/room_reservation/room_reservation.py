# Copyright (c) 2026, Hotel_management and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class RoomReservation(Document):
	def validate(self):
		bed=frappe.db.get_value("Hotel Room Type",self.room_type,"extra_bed")
		if bed < self.extra_bed:
			frappe.throw(f"Only {bed} extra bed allowed for {self.room_type} room")

	def before_submit(self):
		payment = frappe.get_all("Payment",
						   {
	      "purpose":"Reservation",
		  "member_name":self.member,
		  "docstatus":1
		  }
		)
		if payment:
			self.paid=1
		else:
			frappe.throw("Payment is pending")
		

	def on_submit(self):
		frappe.db.set_value("Hotel Room", self.room_number, "current_status", "Occupied")
		mail = frappe.db.get_single_value("Hotel Settings","auto_mail_to_visitor")
		if not mail:
			frappe.msgprint("Auto email option is off")
			return
		template = frappe.get_doc("Email Template", "Reservation")
		message = frappe.render_template(
			template.response,
			{"doc": self}
		)
		frappe.sendmail(
			recipients=self.email,
			subject=template.subject,
			message=message
		)

	def on_cancel(self):
		frappe.db.set_value("Hotel Room", self.room_number, "current_status", "Available")
	

@frappe.whitelist()
def demo(number):
	dummy = frappe.db.get_all("Facilities",filters={"parent": number},fields=["facilities"] )
	return dummy