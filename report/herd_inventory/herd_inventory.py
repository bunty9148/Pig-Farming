import frappe


def execute(filters=None):
    columns = [
        {"label": "Pig", "fieldname": "name", "fieldtype": "Link", "options": "Pig", "width": 140},
        {"label": "Tag Number", "fieldname": "tag_number", "fieldtype": "Data", "width": 120},
        {"label": "Sex", "fieldname": "sex", "fieldtype": "Data", "width": 80},
        {"label": "Breed", "fieldname": "breed", "fieldtype": "Link", "options": "Pig Breed", "width": 140},
        {"label": "Status", "fieldname": "status", "fieldtype": "Data", "width": 100},
        {"label": "Current Pen", "fieldname": "current_pen", "fieldtype": "Link", "options": "Pig Pen", "width": 130},
        {"label": "Current Weight", "fieldname": "current_weight", "fieldtype": "Float", "width": 120},
    ]
    data = frappe.get_all(
        "Pig",
        fields=["name", "tag_number", "sex", "breed", "status", "current_pen", "current_weight"],
        order_by="modified desc",
    )
    return columns, data

