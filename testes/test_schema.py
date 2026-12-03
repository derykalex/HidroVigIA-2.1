import sqlite3, unittest
from pathlib import Path
class SchemaTest(unittest.TestCase):
 def test_ph(self):
    db=sqlite3.connect(":memory:")
    db.executescript((Path(__file__).resolve().parents[1]/"database/schema.sql").read_text())
    with self.assertRaises(sqlite3.IntegrityError):
        db.execute("INSERT INTO readings(site,ph,ntu,temp,ec,source) VALUES('x',15,2,26,250,'simulado')")
if __name__=="__main__": unittest.main()
