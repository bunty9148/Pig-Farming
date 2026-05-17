import frappe


def execute(filters=None):
    columns = [
        {"label": "Sow", "fieldname": "sow", "fieldtype": "Link", "options": "Pig", "width": 140},
        {"label": "Litters", "fieldname": "litters", "fieldtype": "Int", "width": 100},
        {"label": "Born Alive", "fieldname": "born_alive", "fieldtype": "Int", "width": 120},
        {"label": "Total Born", "fieldname": "total_born", "fieldtype": "Int", "width": 120},
    ]
    data = frappe.db.sql(
        """
        select sow, count(name) as litters, sum(born_alive) as born_alive, sum(total_born) as total_born
        from `tabFarrowing Record`
        group by sow
        order by born_alive desc
        """,
        as_dict=True,
    )
    return columns, data

