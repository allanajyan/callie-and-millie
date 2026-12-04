import tempfile
import unittest
from pathlib import Path
from storage import Store

class StorageTests(unittest.TestCase):
    def test_guild_isolation_and_care(self):
        with tempfile.TemporaryDirectory() as tmp:
            s=Store(Path(tmp)/"test.sqlite3")
            try:
                s.set(1,"ai","1")
                self.assertEqual(s.get(2,"ai"),"")
                s.case(1,2,3,"warn","test")
                self.assertEqual(len(s.cases(1,3)),1)
                self.assertEqual(s.cases(2,3),[])
                self.assertEqual(s.care(1,"feed"),(1,0))
                self.assertEqual(s.care(2),(0,0))
                s.mark_idle(1,5,100)
                self.assertEqual(s.last_idle(1,5),100)
                self.assertEqual(s.last_idle(2,5),0)
            finally: s.db.close()
