# Created By: Virgil Dupras
# Created On: 2009-10-23
# Copyright 2015 Hardcoded Software (http://www.hardcoded.net)
#
# This software is licensed under the "GPLv3" License as described in the "LICENSE" file,
# which should be included with this package. The terms are also available at
# http://www.gnu.org/licenses/gpl-3.0.html

import os
import sqlite3
import typing
from os import urandom

from pathlib import Path
from dupeguru.hscommon.testutil import eq_
from dupeguru.core.tests.directories_test import create_fake_fs, make_folder_link

from dupeguru.core import engine, fs

hasher: typing.Callable
try:
    import xxhash

    hasher = xxhash.xxh128
except ImportError:
    import hashlib

    hasher = hashlib.md5


def create_fake_fs_with_random_data(rootpath):
    rootpath = rootpath.joinpath("fs")
    rootpath.mkdir()
    rootpath.joinpath("dir1").mkdir()
    rootpath.joinpath("dir2").mkdir()
    rootpath.joinpath("dir3").mkdir()
    data1 = urandom(200 * 1024)  # 200KiB
    data2 = urandom(1024 * 1024)  # 1MiB
    data3 = urandom(10 * 1024 * 1024)  # 10MiB
    with rootpath.joinpath("file1.test").open("wb") as fp:
        fp.write(data1)
    with rootpath.joinpath("file2.test").open("wb") as fp:
        fp.write(data2)
    with rootpath.joinpath("file3.test").open("wb") as fp:
        fp.write(data3)
    with rootpath.joinpath("dir1", "file1.test").open("wb") as fp:
        fp.write(data1)
    with rootpath.joinpath("dir2", "file2.test").open("wb") as fp:
        fp.write(data2)
    with rootpath.joinpath("dir3", "file3.test").open("wb") as fp:
        fp.write(data3)
    return rootpath


def test_size_aggregates_subfiles(tmpdir):
    p = create_fake_fs(Path(str(tmpdir)))
    b = fs.Folder(p)
    eq_(b.size, 12)


def test_digest_aggregate_subfiles_sorted(tmpdir):
    # dir.allfiles can return child in any order. Thus, bundle.digest must aggregate
    # all files' digests it contains, but it must make sure that it does so in the
    # same order everytime.
    p = create_fake_fs_with_random_data(Path(str(tmpdir)))
    b = fs.Folder(p)
    digest1 = fs.File(p.joinpath("dir1", "file1.test")).digest
    digest2 = fs.File(p.joinpath("dir2", "file2.test")).digest
    digest3 = fs.File(p.joinpath("dir3", "file3.test")).digest
    digest4 = fs.File(p.joinpath("file1.test")).digest
    digest5 = fs.File(p.joinpath("file2.test")).digest
    digest6 = fs.File(p.joinpath("file3.test")).digest
    # The expected digest is the hash of digests for folders and the direct digest for files
    folder_digest1 = hasher(digest1).digest()
    folder_digest2 = hasher(digest2).digest()
    folder_digest3 = hasher(digest3).digest()
    digest = hasher(folder_digest1 + folder_digest2 + folder_digest3 + digest4 + digest5 + digest6).digest()
    eq_(b.digest, digest)


def test_partial_digest_aggregate_subfile_sorted(tmpdir):
    p = create_fake_fs_with_random_data(Path(str(tmpdir)))
    b = fs.Folder(p)
    digest1 = fs.File(p.joinpath("dir1", "file1.test")).digest_partial
    digest2 = fs.File(p.joinpath("dir2", "file2.test")).digest_partial
    digest3 = fs.File(p.joinpath("dir3", "file3.test")).digest_partial
    digest4 = fs.File(p.joinpath("file1.test")).digest_partial
    digest5 = fs.File(p.joinpath("file2.test")).digest_partial
    digest6 = fs.File(p.joinpath("file3.test")).digest_partial
    # The expected digest is the hash of digests for folders and the direct digest for files
    folder_digest1 = hasher(digest1).digest()
    folder_digest2 = hasher(digest2).digest()
    folder_digest3 = hasher(digest3).digest()
    digest = hasher(folder_digest1 + folder_digest2 + folder_digest3 + digest4 + digest5 + digest6).digest()
    eq_(b.digest_partial, digest)

    digest1 = fs.File(p.joinpath("dir1", "file1.test")).digest_samples
    digest2 = fs.File(p.joinpath("dir2", "file2.test")).digest_samples
    digest3 = fs.File(p.joinpath("dir3", "file3.test")).digest_samples
    digest4 = fs.File(p.joinpath("file1.test")).digest_samples
    digest5 = fs.File(p.joinpath("file2.test")).digest_samples
    digest6 = fs.File(p.joinpath("file3.test")).digest_samples
    # The expected digest is the digest of digests for folders and the direct digest for files
    folder_digest1 = hasher(digest1).digest()
    folder_digest2 = hasher(digest2).digest()
    folder_digest3 = hasher(digest3).digest()
    digest = hasher(folder_digest1 + folder_digest2 + folder_digest3 + digest4 + digest5 + digest6).digest()
    eq_(b.digest_samples, digest)


def test_has_file_attrs(tmpdir):
    # a Folder must behave like a file, so it must have mtime attributes
    b = fs.Folder(Path(str(tmpdir)))
    assert b.mtime > 0
    eq_(b.extension, "")


def test_unreadable_digests_never_match(tmpdir, monkeypatch):
    # When a drive drops out while files are hashed, stat() fails in the digest cache. The digests
    # used to be b"" then, so that two different files of the same size matched at 100%.
    root = Path(str(tmpdir))
    root.joinpath("a").write_bytes(b"a" * 5000)
    root.joinpath("b").write_bytes(b"b" * 5000)
    files = [fs.File(root.joinpath("a")), fs.File(root.joinpath("b"))]
    for f in files:
        f.is_ref = False
        f.size  # read while the drive is still there

    def stat(self, *args, **kwargs):
        raise OSError(5, "Input/output error")

    monkeypatch.setattr(Path, "stat", stat)
    for f in files:
        assert f.digest_partial is None
        assert f.digest is None
        assert f.digest_samples is None
    eq_(engine.get_identical_sets(files), [])


def test_folder_with_an_unreadable_file_has_no_digest(tmpdir, monkeypatch):
    root = Path(str(tmpdir))
    for name in ("one", "two"):
        root.joinpath(name).mkdir()
        root.joinpath(name, "file").write_bytes(b"x" * 100)
    real_get = fs.FilesDB.get

    def get(self, path, key):
        if path.parent.name == "one":
            raise OSError(5, "Input/output error")
        return real_get(self, path, key)

    monkeypatch.setattr(fs.FilesDB, "get", get)
    one, two, one_again = (fs.Folder(root.joinpath(name)) for name in ("one", "two", "one"))
    for folder in (one, two, one_again):
        folder.is_ref = False
    assert one.digest is None
    assert two.digest is not None
    eq_(engine.get_identical_sets([one, one_again]), [])


def test_hash_cache_commits_its_writes_together(tmpdir, monkeypatch):
    # Committing each write made the disk sync each one: thousands of syncs on a first scan.
    import sqlite3

    root = Path(str(tmpdir))
    db_path = str(root.joinpath("hash_cache.db"))
    db = fs.FilesDB()
    db.connect(db_path)
    monkeypatch.setattr(db, "COMMIT_EVERY", 3)
    monkeypatch.setattr(db, "COMMIT_AFTER", 3600)
    paths = []
    for i in range(4):
        path = root.joinpath(f"file{i}")
        path.write_bytes(b"x" * (i + 1))
        paths.append(path)

    def committed():
        other = sqlite3.connect(db_path)
        try:
            return other.execute("SELECT count(*) FROM files").fetchone()[0]
        finally:
            other.close()

    db.put(paths[0], "digest", b"d0")
    db.put(paths[1], "digest", b"d1")
    eq_(committed(), 0)
    eq_(db.get(paths[0], "digest"), b"d0")  # read before it's committed, without committing it
    eq_(committed(), 0)
    db.put(paths[2], "digest", b"d2")  # the third write commits them
    eq_(committed(), 3)
    db.put(paths[3], "digest", b"d3")
    eq_(committed(), 3)
    db.commit()
    eq_(committed(), 4)
    db.put(paths[0], "digest_partial", b"p0")
    db.close()  # commits too
    other = sqlite3.connect(db_path)
    eq_(other.execute("SELECT digest_partial FROM files WHERE path=?", (str(paths[0]),)).fetchone()[0], b"p0")
    other.close()


def test_hash_cache_commits_writes_waiting_for_a_while(tmpdir, monkeypatch):
    import sqlite3

    root = Path(str(tmpdir))
    db_path = str(root.joinpath("hash_cache.db"))
    db = fs.FilesDB()
    db.connect(db_path)
    clock = [100.0]
    monkeypatch.setattr(fs.time, "monotonic", lambda: clock[0])
    paths = []
    for i in range(3):
        path = root.joinpath(f"file{i}")
        path.write_bytes(b"x" * (i + 1))
        paths.append(path)

    def committed():
        other = sqlite3.connect(db_path)
        try:
            return other.execute("SELECT count(*) FROM files").fetchone()[0]
        finally:
            other.close()

    db.put(paths[0], "digest", b"d0")
    clock[0] += 0.5
    db.put(paths[1], "digest", b"d1")
    eq_(committed(), 0)
    clock[0] += 0.6  # more than a second after the first one waiting
    db.put(paths[2], "digest", b"d2")
    eq_(committed(), 3)
    db.close()


def test_hash_cache_can_be_closed_twice(tmpdir):
    # Quitting with Ctrl-C does it: it used to show the crash dialog.
    root = Path(str(tmpdir))
    path = root.joinpath("file")
    path.write_bytes(b"x")
    db = fs.FilesDB()
    db.connect(str(root.joinpath("hash_cache.db")))
    db.put(path, "digest", b"d")
    db.close()
    db.close()
    db.connect(str(root.joinpath("hash_cache.db")))
    eq_(db.get(path, "digest"), b"d")
    db.close()


def test_updated_file_does_not_reuse_stale_digests(tmpdir):
    db = fs.FilesDB()
    db.connect(str(tmpdir.join("digests.db")))
    try:
        path = Path(str(tmpdir.join("file.test")))
        path.write_bytes(b"old")
        db.put(path, "digest", b"old digest")

        old_stat = path.stat()
        path.write_bytes(b"new")
        os.utime(path, ns=(old_stat.st_atime_ns + 1_000_000_000, old_stat.st_mtime_ns + 1_000_000_000))
        db.put(path, "digest_partial", b"new partial digest")

        eq_(db.get(path, "digest"), None)
        eq_(db.get(path, "digest_partial"), b"new partial digest")
    finally:
        db.close()


def test_edited_copy_is_not_a_duplicate_anymore(tmpdir, monkeypatch):
    # The change is past the part that the partial digest reads.
    db = fs.FilesDB()
    db.connect(str(tmpdir.join("digests.db")))
    monkeypatch.setattr(fs, "filesdb", db)
    original, copy = Path(str(tmpdir.join("original"))), Path(str(tmpdir.join("copy")))
    data = bytearray(100_000)

    def scan():
        files = [fs.File(original), fs.File(copy)]
        for file in files:
            file.is_ref = False
        return len(engine.getmatches_by_contents(files))

    try:
        original.write_bytes(data)
        copy.write_bytes(data)
        eq_(scan(), 1)
        data[90_000] = 1
        mtime_ns = copy.stat().st_mtime_ns + 1_000_000_000
        copy.write_bytes(data)
        os.utime(copy, ns=(mtime_ns, mtime_ns))
        eq_(scan(), 0)
    finally:
        db.close()


def test_digests_of_older_versions_are_discarded(tmpdir):
    # They can be those of a file before it changed, and nothing tells which ones are.
    dbname = str(tmpdir.join("digests.db"))
    path = Path(str(tmpdir.join("file.test")))
    path.write_bytes(b"x")
    db = fs.FilesDB()
    db.connect(dbname)
    db.put(path, "digest", b"maybe stale")
    db.close()
    with sqlite3.connect(dbname) as conn:
        conn.execute("UPDATE schema_version SET version=1")
    conn.close()
    db.connect(dbname)
    try:
        eq_(db.get(path, "digest"), None)
        db.put(path, "digest", b"current")
    finally:
        db.close()
    db.connect(dbname)
    eq_(db.get(path, "digest"), b"current")
    db.close()


def test_folder_digests_include_links_without_following_them(tmpdir):
    root = Path(str(tmpdir))
    target = root.joinpath("target")
    target.mkdir()
    target.joinpath("target.txt").write_bytes(b"target")
    first = root.joinpath("first")
    second = root.joinpath("second")
    for path in (first, second):
        path.mkdir()
        path.joinpath("same.txt").write_bytes(b"same")
    make_folder_link(first.joinpath("link"), target)

    eq_(fs.Folder(first).size, fs.Folder(second).size)
    assert fs.Folder(first).digest != fs.Folder(second).digest
    assert fs.Folder(first).digest_partial != fs.Folder(second).digest_partial
    assert fs.Folder(first).digest_samples != fs.Folder(second).digest_samples

    digest = fs.Folder(first).digest
    target.joinpath("target.txt").write_bytes(b"changed target")
    eq_(fs.Folder(first).digest, digest)

    make_folder_link(second.joinpath("link"), target)
    eq_(fs.Folder(second).digest, digest)


def test_folder_with_an_unreadable_link_has_no_digest(tmpdir, monkeypatch):
    folder, target = Path(str(tmpdir.mkdir("folder"))), Path(str(tmpdir.mkdir("target")))
    make_folder_link(folder.joinpath("link"), target)

    def denied(path):
        raise PermissionError(path)

    monkeypatch.setattr(fs.os, "readlink", denied)
    eq_(fs.Folder(folder).digest, None)


def test_folders_without_data_are_compared(tmpdir):
    # All the folders without any data used to match each other.
    root = Path(str(tmpdir))
    targets = [Path(str(tmpdir.mkdir(name))) for name in ("target1", "target2")]

    def make_folders(prefix, link_targets):
        folders = []
        for index, target in enumerate(link_targets):
            path = root.joinpath(f"{prefix}{index}")
            path.mkdir()
            if target is not None:
                make_folder_link(path.joinpath("link"), target)
            folder = fs.Folder(path)
            folder.is_ref = False
            folders.append(folder)
        return folders

    eq_(engine.getmatches_by_contents(make_folders("different", [None, *targets])), [])
    eq_(len(engine.getmatches_by_contents(make_folders("same", [targets[0], targets[0]]))), 1)
    eq_(len(engine.getmatches_by_contents(make_folders("empty", [None, None]))), 1)
