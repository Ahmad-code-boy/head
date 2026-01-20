// Copyright (c) 2026, nextash  and contributors
// For license information, please see license.txt

frappe.ui.form.on("Demo Data", {
	fetch_data:function(frm){
        frm.call("fetch_data").then(r=>{
            console.log(r.message);
        })
    }
});
