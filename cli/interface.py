#!/usr/bin/env python3
"""OPS System CLI Interface"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from app.database import get_db
import json

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def print_header(text):
    print(f"\n{'='*60}")
    print(f" {text}")
    print(f"{'='*60}\n")

def main_menu():
    while True:
        clear_screen()
        print("\n" + " "*15 + "OPS SYSTEM CLI")
        print(" "*15 + "-"*20)
        print("""
  1. Dashboard - View system overview
  2. Tasks     - Manage tasks
  3. CRM       - Contact management
  4. Outreach  - Campaign management
  5. SOPs      - Standard operating procedures
  6. Calendar  - Event management
  7. Notes     - Quick notes
  0. Exit
        """)
        choice = input("  Select option: ").strip()
        if choice == '1': dashboard()
        elif choice == '2': tasks_menu()
        elif choice == '3': crm_menu()
        elif choice == '4': outreach_menu()
        elif choice == '5': sops_menu()
        elif choice == '6': calendar_menu()
        elif choice == '7': notes_menu()
        elif choice == '0': print("Goodbye!"); break
        else: input("Invalid option. Press Enter...")

def dashboard():
    clear_screen()
    print_header("EXECUTIVE DASHBOARD")
    conn = get_db()
    cur = conn.cursor()
    
    cur.execute('SELECT COUNT(*) FROM tasks WHERE status != "done"')
    print(f"  Pending Tasks:      {cur.fetchone()[0]}")
    cur.execute('SELECT COUNT(*) FROM contacts')
    print(f"  Total Contacts:     {cur.fetchone()[0]}")
    cur.execute('SELECT COUNT(*) FROM sops WHERE status = "active"')
    print(f"  Active SOPs:        {cur.fetchone()[0]}")
    cur.execute('SELECT COUNT(*) FROM events WHERE status = "scheduled"')
    print(f"  Upcoming Events:    {cur.fetchone()[0]}")
    
    cur.execute('SELECT COUNT(*) FROM tasks WHERE status = "done"')
    print(f"  Completed Tasks:    {cur.fetchone()[0]}")
    
    print("\n  RECENT TASKS:")
    cur.execute('SELECT title, status, priority FROM tasks ORDER BY created_at DESC LIMIT 5')
    for row in cur.fetchall():
        print(f"    [{row['status']:12}] {row['title'][:40]}")
    
    conn.close()
    input("\n  Press Enter to continue...")

def tasks_menu():
    while True:
        clear_screen()
        print_header("TASK MANAGEMENT")
        conn = get_db()
        cur = conn.cursor()
        cur.execute('SELECT * FROM tasks ORDER BY created_at DESC')
        tasks = cur.fetchall()
        print(f"  {'#':<3} {'Title':<35} {'Priority':<8} {'Status':<12}")
        print("  " + "-"*60)
        for i, t in enumerate(tasks, 1):
            print(f"  {i:<3} {t['title'][:33]:<35} {t['priority']:<8} {t['status']:<12}")
        conn.close()
        print("""
  a. Add new task
  d. Delete task
  0. Back
        """)
        choice = input("  Choice: ").strip()
        if choice == '0': break
        elif choice == 'a':
            title = input("  Title: ").strip()
            if not title: continue
            priority = input("  Priority (low/medium/high) [medium]: ").strip() or 'medium'
            category = input("  Category: ").strip()
            conn = get_db()
            cur = conn.cursor()
            cur.execute('INSERT INTO tasks (title, priority, category) VALUES (?,?,?)', (title, priority, category))
            conn.commit()
            conn.close()
            print("  Task added!")
        elif choice == 'd':
            idx = input("  Task number to delete: ").strip()
            if idx.isdigit():
                conn = get_db()
                cur = conn.cursor()
                cur.execute('SELECT id FROM tasks ORDER BY created_at DESC')
                all_ids = [r['id'] for r in cur.fetchall()]
                if int(idx) <= len(all_ids):
                    cur.execute('DELETE FROM tasks WHERE id = ?', (all_ids[int(idx)-1],))
                    conn.commit()
                    print("  Deleted!")
                conn.close()
        input()

def crm_menu():
    while True:
        clear_screen()
        print_header("CRM - CONTACT MANAGEMENT")
        conn = get_db()
        cur = conn.cursor()
        cur.execute('SELECT * FROM contacts ORDER BY created_at DESC')
        contacts = cur.fetchall()
        print(f"  {'#':<3} {'Name':<20} {'Company':<18} {'Status':<10}")
        print("  " + "-"*55)
        for i, c in enumerate(contacts, 1):
            print(f"  {i:<3} {c['name'][:18]:<20} {c['company'][:16]:<18} {c['status']:<10}")
        conn.close()
        print("\n  a. Add contact | 0. Back")
        choice = input("  Choice: ").strip()
        if choice == '0': break
        elif choice == 'a':
            name = input("  Name: ").strip()
            if not name: continue
            email = input("  Email: ").strip()
            phone = input("  Phone: ").strip()
            company = input("  Company: ").strip()
            status = input("  Status (lead/prospect/customer) [lead]: ").strip() or 'lead'
            conn = get_db()
            cur = conn.cursor()
            cur.execute('INSERT INTO contacts (name, email, phone, company, status) VALUES (?,?,?,?,?)', (name, email, phone, company, status))
            conn.commit()
            conn.close()
            print("  Contact added!")
        input()

def outreach_menu():
    while True:
        clear_screen()
        print_header("OUTREACH CAMPAIGNS")
        conn = get_db()
        cur = conn.cursor()
        cur.execute('SELECT * FROM outreach ORDER BY created_at DESC')
        campaigns = cur.fetchall()
        print(f"  {'#':<3} {'Campaign':<20} {'Progress':<15} {'Status':<10}")
        print("  " + "-"*50)
        for i, c in enumerate(campaigns, 1):
            pct = f"{c['sent_count']}/{c['target_count']}" if c['target_count'] else "0/0"
            print(f"  {i:<3} {c['name'][:18]:<20} {pct:<15} {c['status']:<10}")
        conn.close()
        print("\n  a. Create campaign | 0. Back")
        choice = input("  Choice: ").strip()
        if choice == '0': break
        elif choice == 'a':
            name = input("  Campaign name: ").strip()
            if not name: continue
            subject = input("  Subject: ").strip()
            target = input("  Target count: ").strip()
            conn = get_db()
            cur = conn.cursor()
            cur.execute('INSERT INTO outreach (name, subject, target_count) VALUES (?,?,?)', (name, subject, int(target) if target.isdigit() else 0))
            conn.commit()
            conn.close()
            print("  Campaign created!")
        input()

def sops_menu():
    while True:
        clear_screen()
        print_header("SOP BUILDER")
        conn = get_db()
        cur = conn.cursor()
        cur.execute('SELECT * FROM sops ORDER BY created_at DESC')
        sops = cur.fetchall()
        print(f"  {'#':<3} {'Title':<25} {'Category':<12} {'Version':<8} {'Status':<8}")
        print("  " + "-"*60)
        for i, s in enumerate(sops, 1):
            print(f"  {i:<3} {s['title'][:23]:<25} {s['category']:<12} v{s['version']:<7} {s['status']:<8}")
        conn.close()
        print("\n  a. Create SOP | 0. Back")
        choice = input("  Choice: ").strip()
        if choice == '0': break
        elif choice == 'a':
            title = input("  Title: ").strip()
            if not title: continue
            category = input("  Category: ").strip()
            version = input("  Version [1.0]: ").strip() or '1.0'
            print("  Content (type 'END' on a new line to finish):")
            lines = []
            while True:
                line = input("  ")
                if line.strip() == 'END': break
                lines.append(line)
            content = '\n'.join(lines)
            conn = get_db()
            cur = conn.cursor()
            cur.execute('INSERT INTO sops (title, content, category, version) VALUES (?,?,?,?)', (title, content, category, version))
            conn.commit()
            conn.close()
            print("  SOP created!")
        input()

def calendar_menu():
    while True:
        clear_screen()
        print_header("CALENDAR & EVENTS")
        conn = get_db()
        cur = conn.cursor()
        cur.execute('SELECT * FROM events ORDER BY start_time')
        events = cur.fetchall()
        print(f"  {'#':<3} {'Event':<25} {'Start':<18} {'Location':<15}")
        print("  " + "-"*65)
        for i, e in enumerate(events, 1):
            print(f"  {i:<3} {e['title'][:23]:<25} {e['start_time'][:16]:<18} {e['location'][:13]:<15}")
        conn.close()
        print("\n  a. Add event | 0. Back")
        choice = input("  Choice: ").strip()
        if choice == '0': break
        elif choice == 'a':
            title = input("  Event title: ").strip()
            if not title: continue
            start = input("  Start (YYYY-MM-DD HH:MM): ").strip()
            end = input("  End (YYYY-MM-DD HH:MM): ").strip()
            location = input("  Location: ").strip()
            conn = get_db()
            cur = conn.cursor()
            cur.execute('INSERT INTO events (title, start_time, end_time, location) VALUES (?,?,?,?)', (title, start, end, location))
            conn.commit()
            conn.close()
            print("  Event added!")
        input()

def notes_menu():
    while True:
        clear_screen()
        print_header("QUICK NOTES")
        conn = get_db()
        cur = conn.cursor()
        cur.execute('SELECT * FROM notes ORDER BY created_at DESC')
        notes = cur.fetchall()
        for i, n in enumerate(notes, 1):
            print(f"  {i}. {n['title']}")
            if n['content']:
                for line in n['content'][:200].split('\n')[:3]:
                    print(f"     {line}")
        conn.close()
        print("\n  a. Add note | d. Delete | 0. Back")
        choice = input("  Choice: ").strip()
        if choice == '0': break
        elif choice == 'a':
            title = input("  Title: ").strip()
            if not title: continue
            content = input("  Content: ").strip()
            conn = get_db()
            cur = conn.cursor()
            cur.execute('INSERT INTO notes (title, content) VALUES (?,?)', (title, content))
            conn.commit()
            conn.close()
        input()

if __name__ == '__main__':
    main_menu()
