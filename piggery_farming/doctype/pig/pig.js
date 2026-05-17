frappe.ui.form.on("Pig", {
    refresh(frm) {
        frm.set_query("current_pen", () => ({
            filters: {
                status: ["in", ["Available", "Occupied"]]
            }
        }));
    }
});

