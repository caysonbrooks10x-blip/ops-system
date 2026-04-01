import sqlite3
import json
import os

DB_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'data', 'ops.db')

def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def dict_from_row(row):
    return dict(zip(row.keys(), row))

def init_db(app=None):
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    conn = get_db()
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT,
            priority TEXT DEFAULT 'medium',
            status TEXT DEFAULT 'pending',
            due_date TEXT,
            assigned_to TEXT,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP,
            updated_at TEXT DEFAULT CURRENT_TIMESTAMP
        )
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS contacts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT,
            phone TEXT,
            company TEXT,
            role TEXT,
            source TEXT,
            tags TEXT,
            stage TEXT DEFAULT 'lead',
            notes TEXT,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        )
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS outreach (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            contact_id INTEGER,
            campaign TEXT,
            subject TEXT,
            body TEXT,
            status TEXT DEFAULT 'pending',
            sent_at TEXT,
            replied_at TEXT,
            meeting_booked INTEGER DEFAULT 0,
            FOREIGN KEY (contact_id) REFERENCES contacts(id)
        )
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS sops (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            category TEXT,
            content TEXT,
            version INTEGER DEFAULT 1,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP,
            updated_at TEXT DEFAULT CURRENT_TIMESTAMP
        )
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS events (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT,
            event_type TEXT,
            start_time TEXT,
            end_time TEXT,
            location TEXT,
            attendees TEXT,
            status TEXT DEFAULT 'scheduled'
        )
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS notes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            content TEXT,
            tags TEXT,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        )
    """)

    row = cur.execute('SELECT COUNT(*) as c FROM tasks').fetchone()
    if row[0] == 0:
        sample_tasks = [
            ('Review Q2 pipeline', 'Go through all open deals and update stages', 'high', 'in_progress', '2026-04-05', 'sales-team'),
            ('Update onboarding SOP', 'Add new GDPR compliance steps', 'medium', 'pending', '2026-04-07', 'ops-team'),
            ('Prepare board deck', 'Q1 results and growth metrics', 'high', 'pending', '2026-04-10', 'ceo'),
            ('Fix broken integration', 'HubSpot sync is dropping 10% of leads', 'critical', 'pending', '2026-04-03', 'engineering'),
        ]
        cur.executemany('INSERT INTO tasks (title, description, priority, status, due_date, assigned_to) VALUES (?,?,?,?,?,?)', sample_tasks)

        sample_contacts = [
            ('Sarah Chen', 'sarah@techvision.ai', '+1-415-555-0142', 'TechVision AI', 'CEO', 'linkedin', '["enterprise","AI"]', 'qualified'),
            ('Marcus Webb', 'marcus@cloudops.io', '+1-212-555-0198', 'CloudOps Inc', 'CTO', 'referral', '["cloud","scaleup"]', 'contacted'),
            ('Priya Sharma', 'priya@dataflow.co', '+1-628-555-0167', 'DataFlow Co', 'VP Engineering', 'conference', '["data","enterprise"]', 'lead'),
            ('James Liu', 'james@startupx.io', '+1-510-555-0134', 'StartupX', 'Founder', 'cold-outreach', '["startup","early-stage"]', 'lead'),
        ]
        cur.executemany('INSERT INTO contacts (name, email, phone, company, role, source, tags, stage) VALUES (?,?,?,?,?,?,?,?)', sample_contacts)

        sample_sops = [
            ('Customer Support Triage', 'support', 'Step 1: Check priority\nStep 2: Respond within SLA\nStep 3: Escalate if needed'),
            ('Lead Qualification', 'sales', 'Step 1: Check company size\nStep 2: Check funding stage\nStep 3: Schedule discovery call'),
            ('Bug Triage Process', 'engineering', 'Step 1: Confirm bug\nStep 2: Assess severity\nStep 3: Assign to engineer'),
        ]
        cur.executemany('INSERT INTO sops (title, category, content) VALUES (?,?,?)', sample_sops)

        sample_events = [
            ('Weekly Leadership Sync', 'Review OKRs and blockers', 'meeting', '2026-04-03 09:00', '2026-04-03 10:00', 'Zoom', '["CEO","CTO"]', 'scheduled'),
            ('Product Roadmap Review', 'Q2 feature prioritization', 'meeting', '2026-04-04 14:00', '2026-04-04 15:30', 'Google Meet', '["Product","Engineering"]', 'scheduled'),
        ]
        cur.executemany('INSERT INTO events (title, description, event_type, start_time, end_time, location, attendees, status) VALUES (?,?,?,?,?,?,?,?)', sample_events)

        sample_notes = [
            ('Board Strategy Notes', 'Key points: Focus on enterprise segment, reduce CAC by 20%', '["board","strategy"]'),
            ('Product Vision 2026', 'Launch AI-native features, expand to EMEA, hit $5M ARR', '["product","vision"]'),
        ]
        cur.executemany('INSERT INTO notes (title, content, tags) VALUES (?,?,?)', sample_notes)

        conn.commit()
    conn.close()
