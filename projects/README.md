# Practical Python Applications
Run from the repository root. All five tools use the standard library.

| Tool | Example |
|---|---|
| Financial Tracker | `python -m projects.financial_tracker --income 100 --expense 20` |
| Inventory Manager | `python -m projects.inventory_manager --add Pen 3 --remove Pen 1` |
| Data Analytics Engine | `python -m projects.data_analytics_engine projects/sample_sales.csv sales` |
| File Automation Toolkit | `python -m projects.file_automation_toolkit projects` |
| Task Management System | `python -m projects.task_management_system tasks.local.json add Study` |

The finance and inventory tools are in-memory demonstrations. CSV data must be numeric and finite. The file organiser is intentionally preview-only and does not resolve destination collisions. The task tool persists JSON in a dedicated local file; it is single-user and uses atomic file replacement but does not provide concurrent access protection. Use a disposable file and do not commit personal data. To list tasks, use `python -m projects.task_management_system tasks.local.json list`; to complete task 1, use `python -m projects.task_management_system tasks.local.json complete 1`.
