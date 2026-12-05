"""Offline concurrency tests for the exact SQL installed by the operator."""
from contextlib import closing
import os
import concurrent.futures
from pathlib import Path
import sqlite3
import tempfile
import unittest

SCHEMA = Path(__file__).with_name('budget.sql')

class Reservation(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(dir=os.environ.get('TMPDIR') or None)
        self.addCleanup(self.tmp.cleanup)
        self.db = str(Path(self.tmp.name) / 'store.db')
        with closing(sqlite3.connect(self.db)) as db, db:
            db.executescript(SCHEMA.read_text())

    def reserve(self, i, cost=7, cap=35, rate=2, global_rate=20):
        from contextlib import closing
        with closing(sqlite3.connect(self.db, timeout=10)) as db:
            try:
                db.execute('INSERT INTO vcp_reserve(client,cost,cap,rate,global_rate) VALUES (?,?,?,?,?)', (str(i), cost, cap, rate, global_rate))
                db.commit()
                return True
            except sqlite3.IntegrityError as err:
                self.assertIn('vcp_limit', str(err))
                return False

    def test_concurrent_workers_cannot_overspend(self):
        with concurrent.futures.ThreadPoolExecutor(max_workers=12) as pool:
            self.assertEqual(sum(pool.map(self.reserve, range(20))), 5)

    def test_denial_does_not_consume_budget(self):
        self.assertTrue(self.reserve(1, cap=14, rate=1))
        self.assertFalse(self.reserve(1, cap=14, rate=1))
        self.assertTrue(self.reserve(2, cap=14, rate=1))
        self.assertFalse(self.reserve(3, cap=14, rate=1))

    def test_global_rate_and_expiry(self):
        self.assertTrue(self.reserve(1, global_rate=1))
        self.assertFalse(self.reserve(2, global_rate=1))
        with closing(sqlite3.connect(self.db)) as db, db:
            db.execute('UPDATE vcp_meter SET minute=0')
            db.execute('UPDATE vcp_clients SET minute=0')
        self.assertTrue(self.reserve(1, global_rate=1))
        with closing(sqlite3.connect(self.db)) as db, db:
            self.assertEqual(db.execute('SELECT spent FROM vcp_meter').fetchone(), (14,))

if __name__ == '__main__':
    unittest.main()
