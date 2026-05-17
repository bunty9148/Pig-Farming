frappe.ui.form.on("Feed Consumption", {
    quantity: calculate_total,
    rate: calculate_total
});

function calculate_total(frm) {
    frm.set_value("total_cost", (frm.doc.quantity || 0) * (frm.doc.rate || 0));
}

