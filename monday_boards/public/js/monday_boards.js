frappe.provide("monday_boards");

monday_boards.open_board_summary = function(board) {
    frappe.call({
        method: "monday_boards.api.board_summary",
        args: { board: board },
        callback: function(r) {
            const rows = (r.message || []).map(x => `<tr><td>${x.group}</td><td>${x.items}</td><td>${x.done}</td><td>${x.overdue}</td></tr>`).join("");
            frappe.msgprint({
                title: __("Board Summary"),
                indicator: "blue",
                message: `<table class="table table-bordered"><thead><tr><th>Group</th><th>Items</th><th>Done</th><th>Overdue</th></tr></thead><tbody>${rows}</tbody></table>`
            });
        }
    });
};
