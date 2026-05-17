import frappe
from frappe.model.document import Document


class FeedConsumption(Document):
    def validate(self):
        self.total_cost = (self.quantity or 0) * (self.rate or 0)

