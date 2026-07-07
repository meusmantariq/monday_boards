import frappe


def after_install():
    """Create roles and starter board templates after app install."""
    for role in ("Monday Boards Manager", "Monday Boards User"):
        if not frappe.db.exists("Role", role):
            frappe.get_doc({"doctype": "Role", "role_name": role}).insert(ignore_permissions=True)

    if not frappe.db.exists("MB Template", "Default Project Board"):
        frappe.get_doc({
            "doctype": "MB Template",
            "template_name": "Default Project Board",
            "template_type": "Board",
            "description": "Default board with New, Working, Review, Done groups.",
            "is_standard": 1,
        }).insert(ignore_permissions=True)

    frappe.db.commit()
