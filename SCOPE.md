# Scope

This version implements the backend data model, Desk DocTypes, APIs, event hooks, and lightweight Desk UI enhancements needed for a Monday.com-like Work OS in Frappe v14.

Implemented objects:
- Workspace
- Board
- Board Member
- Board Group
- Item
- Column
- Item Value
- View
- Automation Rule
- Automation Action
- Dashboard
- Checklist
- Checklist Item
- Activity Log
- Template

Implemented behaviors:
- Board/group/item hierarchy
- Public/private/archive flags
- Multiple view records
- Automation condition/action records
- Activity log on item changes
- Basic whitelisted APIs for board creation, item movement, value update, and dashboard summary
- ERPNext link fields
- Frappe comments and files supported using native DocType attachments/comments

Advanced pixel-perfect Monday.com UI and drag-drop SPA can be added later using Vue/React/Desk page; current version focuses on a stable installable Frappe app foundation.
