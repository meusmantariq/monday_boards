import json
import frappe
from frappe import _
from frappe.utils import now_datetime, get_datetime


def _as_dict(data):
    if isinstance(data, str):
        return json.loads(data or "{}")
    return data or {}


@frappe.whitelist()
def create_board(workspace, board_name, visibility="Private"):
    doc = frappe.get_doc({
        "doctype": "MB Board",
        "board_name": board_name,
        "workspace": workspace,
        "visibility": visibility,
    })
    doc.insert()
    for idx, group in enumerate(["New", "Working", "Review", "Done"], start=1):
        frappe.get_doc({
            "doctype": "MB Board Group",
            "group_name": group,
            "board": doc.name,
            "sort_order": idx,
            "color": "#579bfc" if idx == 1 else "#00c875" if idx == 4 else "#fdab3d",
        }).insert()
    return doc.name


@frappe.whitelist()
def add_item(board, group, item_name, owner_user=None, due_date=None):
    item = frappe.get_doc({
        "doctype": "MB Item",
        "item_name": item_name,
        "board": board,
        "board_group": group,
        "owner_user": owner_user or frappe.session.user,
        "due_date": due_date,
    })
    item.insert()
    return item.name


@frappe.whitelist()
def move_item(item, target_group):
    doc = frappe.get_doc("MB Item", item)
    old = doc.board_group
    doc.board_group = target_group
    doc.save()
    add_activity("MB Item", doc.name, "Moved", f"Moved from {old} to {target_group}")
    return {"item": doc.name, "old_group": old, "new_group": target_group}


@frappe.whitelist()
def update_item_value(item, column, value):
    existing = frappe.db.exists("MB Item Value", {"item": item, "column": column})
    if existing:
        doc = frappe.get_doc("MB Item Value", existing)
        doc.value = value
        doc.save()
    else:
        doc = frappe.get_doc({"doctype": "MB Item Value", "item": item, "column": column, "value": value})
        doc.insert()
    add_activity("MB Item", item, "Column Updated", f"Updated {column}")
    return doc.name


@frappe.whitelist()
def board_summary(board):
    groups = frappe.get_all("MB Board Group", filters={"board": board, "archived": 0}, fields=["name", "group_name", "sort_order"], order_by="sort_order asc")
    data = []
    for g in groups:
        data.append({
            "group": g.group_name,
            "group_id": g.name,
            "items": frappe.db.count("MB Item", {"board": board, "board_group": g.name, "archived": 0}),
            "done": frappe.db.count("MB Item", {"board": board, "board_group": g.name, "status": "Done", "archived": 0}),
            "overdue": frappe.db.sql("""select count(*) from `tabMB Item` where board=%s and board_group=%s and archived=0 and due_date < curdate() and status not in ('Done','Cancelled')""", (board, g.name))[0][0],
        })
    return data


def add_activity(ref_doctype, ref_name, action, description=None):
    try:
        frappe.get_doc({
            "doctype": "MB Activity Log",
            "reference_doctype": ref_doctype,
            "reference_name": ref_name,
            "action": action,
            "description": description or "",
            "user": frappe.session.user,
        }).insert(ignore_permissions=True)
    except Exception:
        frappe.log_error(frappe.get_traceback(), "Monday Boards Activity Log Failed")


def log_create(doc, method=None):
    add_activity(doc.doctype, doc.name, "Created", f"Created {doc.item_name}")


def log_update(doc, method=None):
    add_activity(doc.doctype, doc.name, "Updated", f"Updated {doc.item_name}")


def log_delete(doc, method=None):
    add_activity(doc.doctype, doc.name, "Deleted", f"Deleted {getattr(doc, 'item_name', doc.name)}")


def run_scheduled_automations():
    # Safe starter scheduler: records that automations exist; detailed execution is API-driven for v0.2.0.
    rules = frappe.get_all("MB Automation Rule", filters={"enabled": 1, "trigger_type": "Schedule"}, fields=["name"])
    for rule in rules:
        add_activity("MB Automation Rule", rule.name, "Schedule Checked", "Scheduled automation checked")
