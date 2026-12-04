import os, sqlite3
from pathlib import Path

class Store:
    def __init__(self, path):
        Path(path).parent.mkdir(parents=True, exist_ok=True)
        self.db = sqlite3.connect(path)
        self.db.execute("PRAGMA journal_mode=WAL")
        self.db.executescript("""
        CREATE TABLE IF NOT EXISTS settings(guild INTEGER, key TEXT, value TEXT, PRIMARY KEY(guild,key));
        CREATE TABLE IF NOT EXISTS cases(id INTEGER PRIMARY KEY, guild INTEGER, actor INTEGER, target INTEGER, action TEXT, reason TEXT, created TEXT DEFAULT CURRENT_TIMESTAMP);
        CREATE TABLE IF NOT EXISTS cats(guild INTEGER PRIMARY KEY, treats INTEGER DEFAULT 0, pets INTEGER DEFAULT 0);
        CREATE TABLE IF NOT EXISTS idle(guild INTEGER, channel INTEGER, last_post REAL, PRIMARY KEY(guild,channel));
        """)
    def get(self,guild,key,default=""):
        row=self.db.execute("SELECT value FROM settings WHERE guild=? AND key=?",(guild,key)).fetchone()
        return row[0] if row else default
    def set(self,guild,key,value):
        with self.db:
            self.db.execute("INSERT INTO settings VALUES(?,?,?) ON CONFLICT(guild,key) DO UPDATE SET value=excluded.value",(guild,key,str(value)))
    def case(self,guild,actor,target,action,reason):
        with self.db:
            return self.db.execute("INSERT INTO cases(guild,actor,target,action,reason) VALUES(?,?,?,?,?)",(guild,actor,target,action,reason)).lastrowid
    def cases(self,guild,target):
        return self.db.execute("SELECT id,action,reason,created FROM cases WHERE guild=? AND target=? ORDER BY id DESC LIMIT 10",(guild,target)).fetchall()
    def care(self,guild,kind=None):
        with self.db:
            self.db.execute("INSERT OR IGNORE INTO cats(guild) VALUES(?)",(guild,))
            if kind == "feed": self.db.execute("UPDATE cats SET treats=treats+1 WHERE guild=?",(guild,))
            if kind == "pet": self.db.execute("UPDATE cats SET pets=pets+1 WHERE guild=?",(guild,))
        return self.db.execute("SELECT treats,pets FROM cats WHERE guild=?",(guild,)).fetchone()
    def last_idle(self,guild,channel):
        row=self.db.execute("SELECT last_post FROM idle WHERE guild=? AND channel=?",(guild,channel)).fetchone()
        return row[0] if row else 0
    def mark_idle(self,guild,channel,now):
        with self.db:
            self.db.execute("INSERT INTO idle VALUES(?,?,?) ON CONFLICT(guild,channel) DO UPDATE SET last_post=excluded.last_post",(guild,channel,now))
