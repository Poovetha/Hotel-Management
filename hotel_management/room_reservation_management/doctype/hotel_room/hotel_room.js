// Copyright (c) 2026, Hotel_management and contributors
// For license information, please see license.txt

frappe.ui.form.on("Hotel Room", {
	// refresh(frm) {

	// },
    room_type(frm) {
        frappe.call({
            method: "hotel_management.room_reservation_management.doctype.hotel_room.hotel_room.demo",
            args: {
                number: frm.doc.room_type
            },
            callback: (r)=>{
                console.log(r.message)
                frm.clear_table("facilities");
                r.message.forEach(function(row) {
                    let child = frm.add_child("facilities");
                    child.facilities = row.facilities;
                });
                frm.refresh_field("facilities");
            }
            
        })
    }

});
