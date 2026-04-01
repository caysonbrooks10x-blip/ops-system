from flask import render_template, request, jsonify
from app.database import get_db
import json

def register_routes(app):
    
    @app.route('/')
    def index():
        return render_template('dashboard.html')
    
    @app.route('/dashboard/data')
    def dashboard_data():
        conn = get_db()
        cur = conn.cursor()
        cur.execute('SELECT COUNT(*) FROM tasks WHERE status != "done"')
        pending_tasks = cur.fetchone()[0]
        cur.execute('SELECT COUNT(*) FROM contacts')
        total_contacts = cur.fetchone()[0]
        cur.execute('SELECT COUNT(*) FROM sops WHERE status = "active"')
        active_sops = cur.fetchone()[0]
        cur.execute('SELECT COUNT(*) FROM events WHERE status = "scheduled"')
        upcoming_events = cur.fetchone()[0]
        cur.execute('SELECT * FROM tasks ORDER BY created_at DESC LIMIT 5')
        tasks = [dict(row) for row in cur.fetchall()]
        cur.execute('SELECT * FROM events WHERE status = "scheduled" ORDER BY start_time LIMIT 5')
        events = [dict(row) for row in cur.fetchall()]
        conn.close()
        return jsonify({'stats': {'pending_tasks': pending_tasks, 'total_contacts': total_contacts, 'active_sops': active_sops, 'upcoming_events': upcoming_events}, 'tasks': tasks, 'events': events})
    
    @app.route('/tasks')
    def tasks_page():
        return render_template('tasks.html')
    
    @app.route('/api/tasks')
    def get_tasks():
        conn = get_db()
        cur = conn.cursor()
        cur.execute('SELECT * FROM tasks ORDER BY created_at DESC')
        tasks = [dict(row) for row in cur.fetchall()]
        conn.close()
        return jsonify(tasks)
    
    @app.route('/api/tasks', methods=['POST'])
    def create_task():
        data = request.json
        conn = get_db()
        cur = conn.cursor()
        cur.execute('INSERT INTO tasks (title, description, priority, status, category) VALUES (?, ?, ?, ?, ?)',
                    (data.get('title'), data.get('description'), data.get('priority', 'medium'), data.get('status', 'pending'), data.get('category', 'general')))
        conn.commit()
        cur.execute('SELECT * FROM tasks WHERE id = ?', (cur.lastrowid,))
        task = dict(cur.fetchone())
        conn.close()
        return jsonify(task)
    
    @app.route('/api/tasks/<int:task_id>', methods=['DELETE'])
    def delete_task(task_id):
        conn = get_db()
        cur = conn.cursor()
        cur.execute('DELETE FROM tasks WHERE id = ?', (task_id,))
        conn.commit()
        conn.close()
        return jsonify({'success': True})
    
    @app.route('/crm')
    def crm_page():
        return render_template('crm.html')
    
    @app.route('/api/contacts')
    def get_contacts():
        conn = get_db()
        cur = conn.cursor()
        cur.execute('SELECT * FROM contacts ORDER BY created_at DESC')
        contacts = [dict(row) for row in cur.fetchall()]
        conn.close()
        return jsonify(contacts)
    
    @app.route('/api/contacts', methods=['POST'])
    def create_contact():
        data = request.json
        conn = get_db()
        cur = conn.cursor()
        cur.execute('INSERT INTO contacts (name, email, phone, company, role, status, notes) VALUES (?, ?, ?, ?, ?, ?, ?)',
                    (data.get('name'), data.get('email'), data.get('phone'), data.get('company'), data.get('role'), data.get('status', 'lead'), data.get('notes')))
        conn.commit()
        cur.execute('SELECT * FROM contacts WHERE id = ?', (cur.lastrowid,))
        contact = dict(cur.fetchone())
        conn.close()
        return jsonify(contact)
    
    @app.route('/api/contacts/<int:contact_id>', methods=['DELETE'])
    def delete_contact(contact_id):
        conn = get_db()
        cur = conn.cursor()
        cur.execute('DELETE FROM contacts WHERE id = ?', (contact_id,))
        conn.commit()
        conn.close()
        return jsonify({'success': True})
    
    @app.route('/outreach')
    def outreach_page():
        return render_template('outreach.html')
    
    @app.route('/api/outreach')
    def get_outreach():
        conn = get_db()
        cur = conn.cursor()
        cur.execute('SELECT * FROM outreach ORDER BY created_at DESC')
        campaigns = [dict(row) for row in cur.fetchall()]
        conn.close()
        return jsonify(campaigns)
    
    @app.route('/api/outreach', methods=['POST'])
    def create_outreach():
        data = request.json
        conn = get_db()
        cur = conn.cursor()
        cur.execute('INSERT INTO outreach (name, subject, target_count) VALUES (?, ?, ?)',
                    (data.get('name'), data.get('subject'), data.get('target_count', 0)))
        conn.commit()
        cur.execute('SELECT * FROM outreach WHERE id = ?', (cur.lastrowid,))
        campaign = dict(cur.fetchone())
        conn.close()
        return jsonify(campaign)
    
    @app.route('/api/outreach/<int:campaign_id>', methods=['DELETE'])
    def delete_outreach(campaign_id):
        conn = get_db()
        cur = conn.cursor()
        cur.execute('DELETE FROM outreach WHERE id = ?', (campaign_id,))
        conn.commit()
        conn.close()
        return jsonify({'success': True})
    
    @app.route('/sops')
    def sops_page():
        return render_template('sops.html')
    
    @app.route('/api/sops')
    def get_sops():
        conn = get_db()
        cur = conn.cursor()
        cur.execute('SELECT * FROM sops ORDER BY created_at DESC')
        sops = [dict(row) for row in cur.fetchall()]
        conn.close()
        return jsonify(sops)
    
    @app.route('/api/sops', methods=['POST'])
    def create_sop():
        data = request.json
        conn = get_db()
        cur = conn.cursor()
        cur.execute('INSERT INTO sops (title, content, category, version) VALUES (?, ?, ?, ?)',
                    (data.get('title'), data.get('content'), data.get('category', 'general'), data.get('version', '1.0')))
        conn.commit()
        cur.execute('SELECT * FROM sops WHERE id = ?', (cur.lastrowid,))
        sop = dict(cur.fetchone())
        conn.close()
        return jsonify(sop)
    
    @app.route('/api/sops/<int:sop_id>', methods=['DELETE'])
    def delete_sop(sop_id):
        conn = get_db()
        cur = conn.cursor()
        cur.execute('DELETE FROM sops WHERE id = ?', (sop_id,))
        conn.commit()
        conn.close()
        return jsonify({'success': True})
    
    @app.route('/calendar')
    def calendar_page():
        return render_template('calendar.html')
    
    @app.route('/api/events')
    def get_events():
        conn = get_db()
        cur = conn.cursor()
        cur.execute('SELECT * FROM events ORDER BY start_time')
        events = [dict(row) for row in cur.fetchall()]
        conn.close()
        return jsonify(events)
    
    @app.route('/api/events', methods=['POST'])
    def create_event():
        data = request.json
        conn = get_db()
        cur = conn.cursor()
        cur.execute('INSERT INTO events (title, start_time, end_time, location) VALUES (?, ?, ?, ?)',
                    (data.get('title'), data.get('start_time'), data.get('end_time'), data.get('location')))
        conn.commit()
        cur.execute('SELECT * FROM events WHERE id = ?', (cur.lastrowid,))
        event = dict(cur.fetchone())
        conn.close()
        return jsonify(event)
    
    @app.route('/api/events/<int:event_id>', methods=['DELETE'])
    def delete_event(event_id):
        conn = get_db()
        cur = conn.cursor()
        cur.execute('DELETE FROM events WHERE id = ?', (event_id,))
        conn.commit()
        conn.close()
        return jsonify({'success': True})
    
    @app.route('/notes')
    def notes_page():
        return render_template('notes.html')
    
    @app.route('/api/notes')
    def get_notes():
        conn = get_db()
        cur = conn.cursor()
        cur.execute('SELECT * FROM notes ORDER BY created_at DESC')
        notes = [dict(row) for row in cur.fetchall()]
        conn.close()
        return jsonify(notes)
    
    @app.route('/api/notes', methods=['POST'])
    def create_note():
        data = request.json
        conn = get_db()
        cur = conn.cursor()
        cur.execute('INSERT INTO notes (title, content) VALUES (?, ?)',
                    (data.get('title'), data.get('content')))
        conn.commit()
        cur.execute('SELECT * FROM notes WHERE id = ?', (cur.lastrowid,))
        note = dict(cur.fetchone())
        conn.close()
        return jsonify(note)
    
    @app.route('/api/notes/<int:note_id>', methods=['DELETE'])
    def delete_note(note_id):
        conn = get_db()
        cur = conn.cursor()
        cur.execute('DELETE FROM notes WHERE id = ?', (note_id,))
        conn.commit()
        conn.close()
        return jsonify({'success': True})
