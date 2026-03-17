### Python Controller (`opportunity.py`)

```python
from frappe.model.document import Document
import frappe
from frappe.utils import flt, today

class Opportunity(Document):
    def validate(self):
        self.validate_status()
        self.validate_value()

    def validate_status(self):
        if self.status not in ["Open", "Closed", "Won", "Lost"]:
            frappe.throw(frappe._("Invalid status: {0}").format(self.status))

    def validate_value(self):
        if self.value and flt(self.value) < 0:
            frappe.throw(frappe._("Value cannot be negative"))

    def before_save(self):
        if not self.closing_date:
            self.closing_date = today()

    def on_update(self):
        frappe.msgprint(frappe._("Opportunity {0} has been updated").format(self.name))
```

### Client Script (`opportunity.js`)

```javascript
frappe.ui.form.on('Opportunity', {
    refresh: function(frm) {
        if (frm.doc.status === 'Won') {
            frm.add_custom_button(__('Create Sales Order'), function() {
                frappe.new_doc('Sales Order', {
                    opportunity: frm.doc.name,
                    customer: frm.doc.company
                });
            }, __('Create'));
        }
    },
    status: function(frm) {
        if (frm.doc.status === 'Closed' || frm.doc.status === 'Lost') {
            frm.set_value('closing_date', frappe.datetime.now_date());
        }
    }
});
```

### Server Script (Optional: `opportunity_server_script.py`)

If you need a server script to perform additional operations, such as sending notifications when an opportunity is won, you can use the following:

```python
# This script can be triggered on specific events like 'on_update' or 'on_submit'
def notify_on_won(doc, method):
    if doc.status == "Won":
        recipients = [doc.contact]
        message = f"Congratulations! The opportunity '{doc.opportunity_name}' has been won."
        frappe.sendmail(recipients=recipients, subject="Opportunity Won", message=message)

# Hook this function to the 'on_update' event in hooks.py
# doc_events = {
#     "Opportunity": {
#         "on_update": "path.to.opportunity_server_script.notify_on_won"
#     }
# }
```

### Notes:
- The Python controller includes validation for the status and value fields.
- The client script adds a custom button to create a Sales Order when the opportunity status is 'Won'.
- The server script is optional and can be used to send notifications or perform other server-side operations when certain conditions are met.