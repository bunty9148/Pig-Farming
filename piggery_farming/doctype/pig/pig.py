import frappe
from frappe.model.document import Document


class Pig(Document):
    def validate(self):
        if self.date_of_birth and self.entry_date and self.date_of_birth > self.entry_date:
            frappe.throw("Date of Birth cannot be after Entry Date.")

