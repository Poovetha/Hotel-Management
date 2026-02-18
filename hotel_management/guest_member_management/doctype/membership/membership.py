# Copyright (c) 2026, Hotel_management and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document
from frappe.utils import add_to_date,now


class Membership(Document):
	def before_submit(self):
		payment = frappe.get_all("Payment",
						   {
	      "purpose":"Membership",
		  "member":self.name,
		  "docstatus":1}
		)
		if payment:
			self.paid=1
		else:
			frappe.throw("Payment is pending")

	def on_submit(self):
		mail = frappe.db.get_single_value("Hotel Settings","auto_mail_to_member")
		if not mail:
			frappe.msgprint("Auto email option is off")
			return
		template = frappe.get_doc("Email Template", "Membership")
		message = frappe.render_template(
			template.response,
			{"doc": self}
		)
		frappe.sendmail(
			recipients=self.email,
			subject=template.subject,
			message=message
		)
			
@frappe.whitelist()
def days(start_date,validity_days,status):
	end_date=add_to_date(start_date,days=int(validity_days))
	if end_date <= now():
		status = "Expired"
	elif end_date >= now():
		status = "Active"
	return {"end":end_date , "stat":status}


# @frappe.whitelist(allow_guest=True)
# def create():
# 	doc = frappe.get_doc({
# 		"doctype":"Membership",
# 		"member_name":"Kavin",
# 		"email":"kavin@gmail.com",
# 		"start_date":frappe.utils.today()
# 	})
# 	doc.insert()

# 	return{
# 			"message":"Created Successfully"
# 		}
	
	
	
