frappe.ui.form.on("MB Activity Log", {
    refresh(frm) {
        if (frm.doc.doctype === "MB Board" && !frm.is_new()) {
            frm.add_custom_button(__("Summary"), () => monday_boards.open_board_summary(frm.doc.name));
        }
    }
});
