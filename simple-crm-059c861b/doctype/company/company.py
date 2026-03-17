Certainly! Below is the code for the `Company` DocType in the `Contacts` module, which is part of the `simple-crm-059c861b` application.

### 1. Python Controller (`company.py`)

```python
# company.py
from frappe.model.document import Document

class Company(Document):
    def validate(self):
        self.validate_website()

    def validate_website(self):
        if self.website and not self.website.startswith("http"):
            frappe.throw(_("Website must start with 'http' or 'https'"))
```

### 2. Client Script (`company.js`)

```javascript
// company.js
frappe.ui.form.on('Company', {
    refresh: function(frm) {
        // Custom button to open the website
        if (frm.doc.website) {
            frm.add_custom_button(__('Open Website'), function() {
                window.open(frm.doc.website, '_blank');
            });
        }
    },
    company_name: function(frm) {
        if (!frm.doc.company_name) {
            frappe.msgprint(__('Please enter the Company Name'));
        }
    }
});
```

### 3. Server Script (Optional)

If you need a server script for additional server-side logic, please specify the requirements. For now, the Python controller handles basic validation.

### Explanation

- **Python Controller (`company.py`)**: This script defines the `Company` class, which inherits from `Document`. It includes a `validate` method to ensure the website URL starts with `http` or `https`.

- **Client Script (`company.js`)**: This script adds a custom button to open the company's website in a new tab if the website field is filled. It also prompts the user to enter a company name if it's missing.

These scripts follow Frappe's best practices and coding conventions, ensuring a smooth integration with the Frappe framework. If you have any additional requirements or need further customization, feel free to ask!