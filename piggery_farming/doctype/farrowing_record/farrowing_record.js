frappe.ui.form.on("Farrowing Record", {
    born_alive: calculate_total,
    stillborn: calculate_total,
    mummified: calculate_total
});

function calculate_total(frm) {
    frm.set_value("total_born", (frm.doc.born_alive || 0) + (frm.doc.stillborn || 0) + (frm.doc.mummified || 0));
}

