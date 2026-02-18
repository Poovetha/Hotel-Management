// Copyright (c) 2026, Hotel_management and contributors
// For license information, please see license.txt

frappe.ui.form.on("Room Reservation", {

    refresh(frm) {
        frm.add_custom_button("Pay", function () {
            frappe.new_doc("Payment", {
                room_reservation: frm.doc.name
            });
        });
    },
    room_type(frm) {
        frm.set_query("room_number", function () {
            return {
                filters: {
                    room_type: frm.doc.room_type,
                    current_status: "Available"
                }
            }
        });
        frm.set_value("room_number", "");
        frm.call({
            method: "demo",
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

