import frappe
from frappe.model.document import Document


class FarrowingRecord(Document):
    def validate(self):
        born_alive = self.born_alive or 0
        stillborn = self.stillborn or 0
        mummified = self.mummified or 0
        self.total_born = born_alive + stillborn + mummified

