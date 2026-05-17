app_name = "piggery_farming"
app_title = "Piggery Farming"
app_publisher = "Piggery Farming"
app_description = "Piggery farming management for ERPNext"
app_email = "admin@example.com"
app_license = "MIT"

fixtures = [
    {
        "dt": "Custom Field",
        "filters": [["module", "=", "Piggery Farming"]],
    },
    {
        "dt": "Property Setter",
        "filters": [["module", "=", "Piggery Farming"]],
    },
]

doctype_js = {}

scheduler_events = {
    "daily": [
        "piggery_farming.tasks.daily"
    ]
}

