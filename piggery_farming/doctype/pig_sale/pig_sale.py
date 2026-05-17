import frappe
from frappe.model.document import Document


class PigSale(Document):
    def validate(self):
        self.total_amount = (self.quantity or 0) * (self.rate or 0)

