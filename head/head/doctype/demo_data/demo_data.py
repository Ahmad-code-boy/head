# Copyright (c) 2026, nextash  and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class DemoData(Document):
	pass


	@frappe.whitelist(allow_guest=True)
	def fetch_data(self):
		doc = frappe.get_all("Item", filters={"is_stock_item": 1}, fields=["item_code", "item_name", "is_stock_item", "description"])
		self.items = []
		for row in doc:
			self.append("items", {
				"item_code": row.item_code,
				"item_name": row.item_name,
				"is_stock_item": row.is_stock_item,
				"description": row.description
			})
		return "Fetched Successfully"
