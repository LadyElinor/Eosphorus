"""Offline invented rows; demonstrate projection and guard distinctions."""
import sqlite3
import unittest

class SettlementReportingTests(unittest.TestCase):
    def test_duplicate_event_changes_total_not_state(self):
        with sqlite3.connect(":memory:") as db:
            db.executescript("""
              CREATE TABLE job (id TEXT PRIMARY KEY, released INTEGER);
              CREATE TABLE counts (id TEXT PRIMARY KEY, n INTEGER, volume INTEGER);
              INSERT INTO job VALUES ('job', 0);
              INSERT INTO counts VALUES ('provider', 0, 0);
            """)
            for _ in range(2):
                db.execute("UPDATE job SET released=1 WHERE id='job'")
                db.execute("UPDATE counts SET n=n+1,volume=volume+5 WHERE id='provider'")
            self.assertEqual(db.execute("SELECT SUM(released) FROM job").fetchone(), (1,))
            self.assertEqual(db.execute("SELECT n,volume FROM counts").fetchone(), (2,10))

    def test_unique_event_and_projection_share_transaction(self):
        with sqlite3.connect(":memory:") as db:
            db.executescript("""
              CREATE TABLE seen (id TEXT PRIMARY KEY);
              CREATE TABLE counts (n INTEGER);
              INSERT INTO counts VALUES (0);
            """)
            for event in ('event-a', 'event-a', 'event-b'):
                with db:
                    inserted = db.execute("INSERT OR IGNORE INTO seen VALUES (?)", (event,))
                    if inserted.rowcount:
                        db.execute("UPDATE counts SET n=n+1")
            self.assertEqual(db.execute("SELECT n FROM counts").fetchone(), (2,))

    def test_expiry_alone_does_not_exclude_completion(self):
        accepted, completed, settled, expired = True, False, False, True
        self.assertTrue(accepted and not completed and not settled)
        self.assertTrue(expired and not completed and not settled)
