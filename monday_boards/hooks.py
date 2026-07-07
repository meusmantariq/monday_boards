app_name = "monday_boards"
app_title = "Monday Boards"
app_publisher = "ASG IT"
app_description = "Monday.com style Work OS for Frappe/ERPNext v14"
app_email = "itsupport@alsaifgraphics.com"
app_license = "MIT"

app_include_css = ["/assets/monday_boards/css/monday_boards.css"]
app_include_js = ["/assets/monday_boards/js/monday_boards.js"]

fixtures = [
    {"dt": "Role", "filters": [["role_name", "in", ["Monday Boards Manager", "Monday Boards User"]]]}
]

after_install = "monday_boards.install.after_install"

doc_events = {
    "MB Item": {
        "after_insert": "monday_boards.api.log_create",
        "on_update": "monday_boards.api.log_update",
        "on_trash": "monday_boards.api.log_delete",
    }
}

scheduler_events = {
    "hourly": ["monday_boards.api.run_scheduled_automations"]
}
