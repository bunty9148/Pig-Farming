frappe.ui.form.on("Pig Sale", {
    quantity: calculate_total,
    rate: calculate_total
});

function calculate_total(frm) {
    frm.set_value("total_amount", (frm.doc.quantity || 0) * (frm.doc.rate || 0));
}

