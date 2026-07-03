# Templates Directory

This directory contains HTML templates for emails and reports.

## Structure

- `email/` - Email templates
- `reports/` - Report templates (for PDF generation)

## Usage

Templates can be rendered using Django's template system:

```python
from django.template.loader import render_to_string

html_content = render_to_string('email/notification.html', context)
```

