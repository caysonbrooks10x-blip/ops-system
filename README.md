# OPS System - Operations Support Platform

Executive OS, CRM automation, outreach operations, and SOP builder.

## Quick Start

```bash
cd ~/portfolio-products/10-operations-support/ops-system
pip install -r requirements.txt
python run.py              # Web UI (http://localhost:5000)
python run.py --cli        # CLI interface
```

## Features

- **Dashboard**: Executive overview with key metrics
- **Tasks**: Task management with priorities and categories
- **CRM**: Contact management (leads, prospects, customers)
- **Outreach**: Campaign tracking and management
- **SOP Builder**: Standard operating procedures
- **Calendar**: Event scheduling
- **Notes**: Quick notes with tags

## Structure

```
ops-system/
  app/           - Flask application
  cli/           - CLI interface
  templates/     - HTML templates
  data/          - SQLite database
  run.py         - Entry point
```
