### Python Controller (`activity.py`)

```python
from frappe.model.document import Document
import frappe
from frappe.utils import now_datetime

class Activity(Document):
    def validate(self):
        self.validate_mandatory_fields()
        self.set_default_date()

    def validate_mandatory_fields(self):
        if not self.activity_type:
            frappe.throw(_("Activity Type is required"))
        if not self.subject:
            frappe.throw(_("Subject is required"))

    def set_default_date(self):
        if not self.date:
            self.date = now_datetime()

    def on_update(self):
        self.log_activity()

    def log_activity(self):
        frappe.logger().info(f"Activity {self.name} updated: {self.subject}")

```

### Client Script (`activity.js`)

```javascript
frappe.ui.form.on('Activity', {
    refresh: function(frm) {
        frm.add_custom_button(__('Create Task'), function() {
            frappe.new_doc('Task', {
                subject: frm.doc.subject,
                description: frm.doc.notes,
                contact: frm.doc.contact,
                company: frm.doc.company
            });
        }, __('Create'));
    },
    activity_type: function(frm) {
        if (frm.doc.activity_type === 'Email') {
            frm.set_df_property('notes', 'reqd', true);
        } else {
            frm.set_df_property('notes', 'reqd', false);
        }
    }
});
```

### Server Script (if requested)

If you need a server script for additional functionality, such as scheduled tasks or event-driven actions, please specify the requirements. For now, the above code covers the basic operations for the `Activity` DocType.