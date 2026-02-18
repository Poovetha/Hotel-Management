// Copyright (c) 2026, Hotel_management and contributors
// For license information, please see license.txt

frappe.ui.form.on("Membership", {
	refresh(frm) {
			frm.add_custom_button("Pay",function(){
				frappe.new_doc("Payment",{
					membership:frm.doc.name
				})
			
			})
	},
	start_date(frm){
		frm.call({
			method:"days",
			args:{
				start_date : frm.doc.start_date,
				validity_days : frm.doc.validity_days,
				status : frm.doc.status
			},
			callback:(r)=>{
				frm.set_value("end_date",r.message.end);
				frm.set_value("status",r.message.stat)
				frm.refresh_field("end_date","status");
				console.log(r.message.stat)
			}
		})
	}
});
