frappe.ui.form.on("Breeding Event", {
    service_date(frm) {
        if (frm.doc.service_date) {
            frm.set_value("expected_farrowing_date", frappe.datetime.add_days(frm.doc.service_date, 114));
        }
    }
});

