import frappe


def execute(filters=None):
    columns = [
        {"label": "Feed Type", "fieldname": "feed_type", "fieldtype": "Link", "options": "Feed Type", "width": 160},
        {"label": "Quantity", "fieldname": "quantity", "fieldtype": "Float", "width": 120},
        {"label": "Total Cost", "fieldname": "total_cost", "fieldtype": "Currency", "width": 140},
    ]
    data = frappe.db.sql(
        """
        select feed_type, sum(quantity) as quantity, sum(total_cost) as total_cost
        from `tabFeed Consumption`
        group by feed_type
        order by total_cost desc
        """,
        as_dict=True,
    )
    return columns, data

