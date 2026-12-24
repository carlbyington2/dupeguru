# Copyright 2016 Virgil Dupras
#
# This software is licensed under the "GPLv3" License as described in the "LICENSE" file,
# which should be included with this package. The terms are also available at
# http://www.gnu.org/licenses/gpl-3.0.html

import os
import os.path as op
import logging
import sqlite3 as sqlite
import time

from dupeguru.core.pe.cache import bytes_to_colors, colors_to_bytes


class SqliteCache:
    """A class to cache picture blocks in a sqlite backend."""

    schema_version = 2
    schema_version_description = "Added blocks for all 8 orientations."

    create_table_query = (
        "CREATE TABLE IF NOT EXISTS "
        "pictures(path TEXT, mtime_ns INTEGER, blocks BLOB, blocks2 BLOB, blocks3 BLOB, "
        "blocks4 BLOB, blocks5 BLOB, blocks6 BLOB, blocks7 BLOB, blocks8 BLOB)"
    )
    create_index_query = "CREATE INDEX IF NOT EXISTS idx_path on pictures (path)"
    drop_table_query = "DROP TABLE IF EXISTS pictures"
    drop_index_query = "DROP INDEX IF EXISTS idx_path"

    # Writes are committed together, every this many or after this many seconds, and by commit()
    # and close(): committing each one makes the disk sync it, which can take milliseconds. The
    # time limit keeps the database from staying locked for long, for another dupeGuru that would
    # write to it. Connections in other processes only see what was committed: close() commits
    # before the scan's processes read the cache.
    COMMIT_EVERY = 1000
    COMMIT_AFTER = 1.0

    def __init__(self, db=":memory:", readonly=False):
        # readonly is not used in the sqlite version of the cache
        self.dbname = db
        self.con = None
        self._uncommitted = 0
        self._first_uncommitted = 0.0
        self._create_con()

    def _write(self, sql, params=()):
        """Executes a statement that writes, in a transaction committed with others."""
        if not self.con.in_transaction:
            self.con.execute("BEGIN")
            self._uncommitted = 0
            self._first_uncommitted = time.monotonic()
        self.con.execute(sql, params)
        self._uncommitted += 1
        if self._uncommitted >= self.COMMIT_EVERY or time.monotonic() - self._first_uncommitted >= self.COMMIT_AFTER:
            self.commit()

    def commit(self):
        if self.con is not None and self.con.in_transaction:
            self.con.execute("COMMIT")
        self._uncommitted = 0

    def __contains__(self, key):
        sql = "select count(*) from pictures where path = ?"
        result = self.con.execute(sql, [key]).fetchall()
        return result[0][0] > 0

    def __delitem__(self, key):
        if key not in self:
            raise KeyError(key)
        sql = "delete from pictures where path = ?"
        self._write(sql, [key])

    # Optimized
    def __getitem__(self, key):
        if isinstance(key, int):
            sql = (
                "select blocks, blocks2, blocks3, blocks4, blocks5, blocks6, blocks7, blocks8 "
                "from pictures "
                "where rowid = ?"
            )
        else:
            sql = (
                "select blocks, blocks2, blocks3, blocks4, blocks5, blocks6, blocks7, blocks8 "
                "from pictures "
                "where path = ?"
            )
        blocks = self.con.execute(sql, [key]).fetchone()
        if blocks:
            result = [bytes_to_colors(block) for block in blocks]
            return result
        else:
            raise KeyError(key)

    def __iter__(self):
        sql = "select path from pictures"
        result = self.con.execute(sql)
        return (row[0] for row in result)

    def __len__(self):
        sql = "select count(*) from pictures"
        result = self.con.execute(sql).fetchall()
        return result[0][0]

    def __setitem__(self, path_str, blocks):
        blocks = [colors_to_bytes(block) for block in blocks]
        if op.exists(path_str):
            mtime = int(os.stat(path_str).st_mtime)
        else:
            mtime = 0
        if path_str in self:
            sql = (
                "update pictures set blocks = ?, blocks2 = ?, blocks3 = ?, blocks4 = ?, blocks5 = ?, blocks6 = ?, "
                "blocks7 = ?, blocks8 = ?, mtime_ns = ?"
                "where path = ?"
            )
        else:
            sql = (
                "insert into pictures(blocks,blocks2,blocks3,blocks4,blocks5,blocks6,blocks7,blocks8,mtime_ns,path) "
                "values(?,?,?,?,?,?,?,?,?,?)"
            )
        try:
            self._write(sql, blocks + [mtime, path_str])
        except sqlite.OperationalError:
            logging.warning("Picture cache could not set value for key %r", path_str)
        except sqlite.DatabaseError as e:
            logging.warning("DatabaseError while setting value for key %r: %s", path_str, str(e))

    def _create_con(self, second_try=False):
        try:
            self.con = sqlite.connect(self.dbname, isolation_level=None)
            self.con.execute("PRAGMA journal_mode=WAL")
            self._check_upgrade()
        except sqlite.DatabaseError as e:  # corrupted db
            if second_try:
                raise  # Something really strange is happening
            logging.warning("Could not create picture cache because of an error: %s", str(e))
            self.con.close()
            os.remove(self.dbname)
            self._create_con(second_try=True)

    def _check_upgrade(self) -> None:
        with self.con as conn:
            has_schema = conn.execute(
                "SELECT NAME FROM sqlite_master WHERE type='table' AND name='schema_version'"
            ).fetchall()
            version = None
            if has_schema:
                row = conn.execute("SELECT version FROM schema_version ORDER BY version DESC").fetchone()
                if row:
                    version = row[0]
            else:
                conn.execute("CREATE TABLE schema_version (version int PRIMARY KEY, description TEXT)")
            if version == self.schema_version:
                # Older builds can recreate pictures without updating schema_version.
                # Check the actual table before trusting the version marker.
                try:
                    # WHERE 1=0 validates column names without reading any cached rows.
                    conn.execute(
                        "SELECT path, mtime_ns, blocks, blocks2, blocks3, blocks4, blocks5, "
                        "blocks6, blocks7, blocks8 FROM pictures WHERE 1=0"
                    )
                except sqlite.OperationalError:
                    version = None
            if version != self.schema_version:
                conn.execute(self.drop_table_query)
                conn.execute(
                    "INSERT OR REPLACE INTO schema_version VALUES (:version, :description)",
                    {"version": self.schema_version, "description": self.schema_version_description},
                )
            conn.execute(self.create_table_query)
            conn.execute(self.create_index_query)

    def clear(self):
        self.close()
        if self.dbname != ":memory:":
            os.remove(self.dbname)
        self._create_con()

    def __del__(self):
        # A cache dropped without close() keeps its writes, as when each was committed.
        try:
            self.close()
        except Exception:
            pass

    def close(self):
        if self.con is not None:
            try:
                self.commit()
            except sqlite.Error as e:
                logging.warning("Picture cache could not commit its last writes: %s", str(e))
            self.con.close()
        self.con = None

    def filter(self, func):
        to_delete = [key for key in self if not func(key)]
        for key in to_delete:
            del self[key]

    def get_id(self, path):
        sql = "select rowid from pictures where path = ?"
        result = self.con.execute(sql, [path]).fetchone()
        if result:
            return result[0]
        else:
            raise ValueError(path)

    def get_multiple(self, rowids):
        placeholders = ",".join("?" * len(rowids))
        sql = (
            "select rowid, blocks, blocks2, blocks3, blocks4, blocks5, blocks6, blocks7, blocks8 "
            f"from pictures where rowid in ({placeholders})"
        )
        cur = self.con.execute(sql, list(rowids))
        return (
            (
                rowid,
                [
                    bytes_to_colors(blocks),
                    bytes_to_colors(blocks2),
                    bytes_to_colors(blocks3),
                    bytes_to_colors(blocks4),
                    bytes_to_colors(blocks5),
                    bytes_to_colors(blocks6),
                    bytes_to_colors(blocks7),
                    bytes_to_colors(blocks8),
                ],
            )
            for rowid, blocks, blocks2, blocks3, blocks4, blocks5, blocks6, blocks7, blocks8 in cur
        )

    def get_color_totals(self, rowids, orientations=1):
        """Yields ``(rowid, block_count, totals)`` for the pictures of ``rowids``: ``totals`` holds,
        for each of the first ``orientations`` stored orientations, the sum of the red, green and
        blue values of all its blocks, read from the stored bytes without making colors of them.
        """
        columns = ["blocks", "blocks2", "blocks3", "blocks4", "blocks5", "blocks6", "blocks7", "blocks8"]
        columns = ", ".join(columns[:orientations])
        rowids = list(rowids)
        for start in range(0, len(rowids), 500):
            part = rowids[start : start + 500]
            placeholders = ",".join("?" * len(part))
            sql = f"select rowid, {columns} from pictures where rowid in ({placeholders})"
            for row in self.con.execute(sql, part):
                blobs = row[1:]
                yield row[0], len(blobs[0] or b"") // 3, [sum(blob) for blob in blobs if blob]

    def purge_outdated(self):
        """Go through the cache and purge outdated records.

        A record is outdated if the picture doesn't exist or if its mtime is greater than the one in
        the db. So is one without any blocks: older versions kept those of the pictures that they
        couldn't read, which this one may be able to.
        """
        todelete = []
        columns = ["blocks", "blocks2", "blocks3", "blocks4", "blocks5", "blocks6", "blocks7", "blocks8"]
        has_blocks = " or ".join(f"length({column}) > 0" for column in columns)
        sql = f"select rowid, path, mtime_ns, {has_blocks} from pictures"
        cur = self.con.execute(sql)
        for rowid, path_str, mtime_ns, readable in cur:
            if readable and mtime_ns and op.exists(path_str):
                picture_mtime = os.stat(path_str).st_mtime
                if int(picture_mtime) <= mtime_ns:
                    # not outdated
                    continue
            todelete.append(rowid)
        for start in range(0, len(todelete), 500):  # SQLite limits the parameters of a query
            part = todelete[start : start + 500]
            placeholders = ",".join("?" * len(part))
            self._write(f"delete from pictures where rowid in ({placeholders})", part)
