"""Puts a built HUD in place without touching anything of the player's, and never half of it.

The build writes the new HUD into a folder of its own (stage). sync() then brings a HUD folder (the project folder in
tf/custom, or the installed copy) to it, file by file:

  - a file is the HUD's when the list the last sync kept beside it (LIST) names it, or the version of the repository
    checked out there holds it (update.bat fetches a new version with git before the build that lists it), or, with no
    list yet (a ZIP never updated, installs older than this module), when the repository ever shipped it
    (hud_files_legacy.txt), or when its content shows the HUD made it (`made`). Every other file, folder and link is
    the player's and stays;
  - one of the player's where the HUD needs the name is kept beside it as <name>.yours (.yours2, ...). Git, which brings
    a new version before it is built, would write over it: update.bat and update.sh run make_way first;
  - the HUD's old files are moved aside, not deleted, until every new one is in place: when one cannot be replaced
    (a program holds it open, the disk is full) all of them go back and Stopped says so.
"""
import contextlib
import errno
import filecmp
import os
import shutil
import stat
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
LEGACY = os.path.join(HERE, 'hud_files_legacy.txt')
LIST = 'hud_files.txt'
TMP = 'hud_update_tmp'
LOCK = 'hud_update.lock'
YOURS = '.yours'
UPDATER = 'update.bat' if os.name == 'nt' else './update.sh'


class Stopped(Exception):
    """The HUD could not be put in place; what was there is as it was, unless the text says otherwise."""


def key(rel):
    """A path as compared (Windows: any case, either separator)."""
    return os.path.normcase(rel.replace('\\', '/')).replace('\\', '/')


def is_link(path):
    """A symbolic link, or on Windows a junction: never followed, always the player's."""
    if os.path.islink(path):
        return True
    try:
        return bool(getattr(os.lstat(path), 'st_reparse_tag', 0) == 0xA0000003)
    except OSError:
        return False


def place_in_custom(project, tf):
    """Where TF2 loads the project folder from: its own path when it is in tf/custom, the link's when it is kept
    elsewhere and linked there (a clone, on Linux most of all), or None when it is not in tf/custom at all."""
    if os.path.basename(os.path.dirname(project)).lower() == 'custom':
        return project
    custom, real = os.path.join(tf, 'custom'), os.path.realpath(project)
    try:
        names = sorted(os.listdir(custom))
    except OSError:
        return None
    return next((p for p in (os.path.join(custom, n) for n in names) if os.path.realpath(p) == real), None)


def write_whole(path, text):
    """A small file written whole: beside it first, then swapped in. The old one stays when that fails."""
    path = os.path.realpath(path)
    fd, tmp = tempfile.mkstemp(prefix=os.path.basename(path) + '.', suffix='.tmp', dir=os.path.dirname(path))
    try:
        with os.fdopen(fd, 'wb') as f:
            f.write(text if isinstance(text, bytes) else text.encode('utf-8', 'surrogateescape'))
        os.replace(tmp, path)
    except BaseException:
        try:
            os.remove(tmp)
        except OSError:
            pass
        raise


def delete_tree(path, must=False):
    """Deletes a folder that holds only the HUD's own files. Windows refuses to delete a file marked read-only: the mark
    goes first. What a program holds open stays; with must, that is an OSError."""
    def unmark(func, p, _):
        try:
            os.chmod(p, stat.S_IWRITE)
            func(p)
        except OSError:
            pass
    if os.name == 'nt':
        shutil.rmtree(path, **{'onexc' if sys.version_info >= (3, 12) else 'onerror': unmark})
    else:
        shutil.rmtree(path, ignore_errors=True)
    if must and os.path.lexists(path):
        raise OSError(f'{path} could not be deleted (a program has a file in it open)')


@contextlib.contextmanager
def temp_folder(prefix):
    """A folder of the build's own among the system's temporary ones, gone afterwards, also when the build stopped. What
    an antivirus scan holds open in it stays there: no reason for an update to fail."""
    path = tempfile.mkdtemp(prefix=prefix)
    try:
        yield path
    finally:
        delete_tree(path)


# ------------------------------------------------------------------ whose a file is
def _names(path):
    with open(path, encoding='utf-8', errors='surrogateescape') as f:
        return {key(l.strip()) for l in f if l.strip() and not l.startswith('#')}


def shipped(root):
    """The files the version checked out in root holds; none when it is no git checkout or git cannot say."""
    if not os.path.lexists(os.path.join(root, '.git')):
        return set()
    try:
        run = subprocess.run(['git', '-C', root, 'ls-tree', '-r', '-z', '--name-only', 'HEAD'], capture_output=True,
                             timeout=120)
    except (OSError, subprocess.SubprocessError):
        return set()
    if run.returncode:
        return set()
    return {key(p) for p in run.stdout.decode('utf-8', 'surrogateescape').split('\0') if p}


def owned(root):
    """The paths (key) that are the HUD's in root. OSError when its list is there but cannot be read."""
    try:
        names = _names(os.path.join(root, LIST))
    except FileNotFoundError:
        names = set()
    if 'info.vdf' not in names:   # no list yet, or not a whole one
        names |= _names(LEGACY) if os.path.isfile(LEGACY) else set()
    return names | shipped(root)


def files_in(root, parts):
    """Every file and link under root's parts, as relative paths; links are not followed. OSError when a folder
    cannot be listed."""
    out = []

    def add(rel):
        path = os.path.join(root, *rel.split('/'))
        if is_link(path) or not os.path.isdir(path):
            out.append(rel)
            return
        for name in sorted(os.listdir(path)):
            add(rel + '/' + name)
    for part in parts:
        if os.path.lexists(os.path.join(root, part)):
            add(part)
    return out


def yours_name(path):
    """A free name beside path for the player's file there: past the highest number in use."""
    base, top = os.path.basename(path) + YOURS, 0
    for name in os.listdir(os.path.dirname(path)):
        rest = name[len(base):] if key(name).startswith(key(base)) else None
        if rest == '':
            top = max(top, 1)
        elif rest and rest.isascii() and rest.isdigit() and len(rest) < 10:
            top = max(top, int(rest))
    return path + YOURS + (str(top + 1) if top else '')


def make_way(root, ref):
    """Before git puts the version ref in place: git writes over all that stands where that version has a file. What is not
    the HUD's there is moved beside it as <name>.yours, a folder or link of the player's on the way to such a file too."""
    def git(*args):
        return subprocess.run(['git', '-C', root, *args], capture_output=True, timeout=120).stdout
    have = owned(root)
    for rel in git('ls-tree', '-r', '-z', '--name-only', ref).decode('utf-8', 'surrogateescape').split('\0'):
        if '/' not in rel or rel.startswith('tools/'):   # the project's own files
            continue
        steps = rel.split('/')
        for i in range(1, len(steps) + 1):
            part, last = '/'.join(steps[:i]), i == len(steps)
            path = _at(root, part)
            if not os.path.lexists(path):
                break
            whole = os.path.isfile(path) and not is_link(path)
            if not last and not whole and not is_link(path):
                continue   # a folder: further down
            if whole and key(part) in have:
                break
            if whole and last:
                with open(path, 'rb') as f:
                    if f.read().replace(b'\r\n', b'\n') == git('cat-file', 'blob', f'{ref}:{rel}').replace(b'\r\n', b'\n'):
                        break   # the very file that comes
            name = yours_name(path)
            os.rename(path, name)
            print(f'  WARNING: a file or folder of yours was where the new version needs its own; it is kept beside it: {name}')
            break


# ------------------------------------------------------------------ putting it in place
def _same(a, b):
    return (not is_link(b) and os.path.isfile(b) and os.path.getsize(a) == os.path.getsize(b)
            and filecmp.cmp(a, b, shallow=False))


def _at(root, rel):
    return os.path.join(root, *rel.split('/'))


def _clear_tmp(root):
    """What an update stopped halfway left: only the HUD's own files are ever put there."""
    tmp = os.path.join(root, TMP)
    if is_link(tmp):
        raise Stopped(f'{tmp} is a link; remove it and run the update again. Nothing was changed.')
    delete_tree(tmp)
    if os.path.lexists(tmp):
        raise Stopped(f'{tmp} could not be deleted (a program has a file in it open). Close it and run the update '
                      'again. Nothing was changed.')


def stage(root):
    """A fresh folder for the new HUD, on the same drive as root."""
    _clear_tmp(root)
    path = os.path.join(root, TMP, 'new')
    os.makedirs(path)
    return path


def link_or_copy(src, dst):
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    try:
        os.link(src, dst)
    except OSError:
        shutil.copy2(src, dst)


def sync(new, dst, parts, made=lambda path: False, extra=()):
    """Bring dst to the HUD in `new` (a folder with the HUD's parts). parts: the entries the HUD makes; extra: single
    files copied along (README...), put in place but not cleared when gone. Returns the player's files that had to be
    kept under another name. Raises Stopped with dst as it was."""
    parts = tuple(parts)
    wanted = files_in(new, parts) + [e for e in extra if os.path.isfile(_at(new, e))]
    if 'info.vdf' not in wanted or 'scripts/hudlayout.res' not in wanted:
        raise Stopped('the new build is not complete. Nothing was changed.')
    os.makedirs(dst, exist_ok=True)
    undo, kept, old_list, listing = [], [], None, False
    list_path = os.path.join(dst, LIST)
    try:
        have = owned(dst)
        old_list = open(list_path, 'rb').read() if os.path.isfile(list_path) else None
        listing = True
        there = files_in(dst, parts)
        ours = lambda rel: not is_link(_at(dst, rel)) and (key(rel) in have or made(_at(dst, rel)))
        names = {key(r) for r in wanted}
        todo = [r for r in wanted if not _same(_at(new, r), _at(dst, r))]
        gone = [r for r in there if key(r) not in names and ours(r)]
        old = os.path.join(dst, TMP, 'old')
        incoming = os.path.join(dst, TMP, 'new')
        if os.path.normcase(os.path.abspath(new)) != os.path.normcase(os.path.abspath(incoming)):
            _clear_tmp(dst)   # an install elsewhere: everything is copied beside it first (a full disk stops here)
            for r in todo:
                os.makedirs(os.path.dirname(_at(incoming, r)), exist_ok=True)
                shutil.copy2(_at(new, r), _at(incoming, r))
        os.makedirs(old, exist_ok=True)

        def move(a, b):
            os.makedirs(os.path.dirname(b), exist_ok=True)
            os.rename(a, b)
            undo.append((b, a))
        for r in todo:   # the player's things under a name the HUD needs, a folder or link on the way included
            steps = r.split('/')
            for i in range(1, len(steps) + 1):
                rel = '/'.join(steps[:i])
                path = _at(dst, rel)
                if not os.path.lexists(path):
                    break
                if i < len(steps) and os.path.isdir(path) and not is_link(path):
                    continue
                if i == len(steps) and os.path.isfile(path) and ours(rel):
                    continue
                if i < len(steps) and ours(rel):   # a file of an older version where a folder is now
                    move(path, _at(old, rel))
                    break
                name = yours_name(path)
                move(path, name)
                kept.append(name)
                break
        write_whole(list_path, '\n'.join(sorted(have | names)) + '\n')   # stopped halfway: all of it is known as ours
        for r in todo:
            path = _at(dst, r)
            if os.path.lexists(path):
                move(path, _at(old, r))
            os.makedirs(os.path.dirname(path), exist_ok=True)
            move(_at(incoming, r), path)
        for r in gone:
            if os.path.lexists(_at(dst, r)):
                move(_at(dst, r), _at(old, r))
        write_whole(list_path, '\n'.join(sorted(names)) + '\n')
    except (OSError, KeyboardInterrupt) as e:
        left = []
        for a, b in reversed(undo):
            try:
                os.makedirs(os.path.dirname(b), exist_ok=True)
                os.rename(a, b)
            except OSError:
                left.append((a, b))
        try:
            if listing:
                if left:   # what is there now is a mix: all of it stays known as the HUD's
                    write_whole(list_path, '\n'.join(sorted(have | names)) + '\n')
                elif old_list is not None:
                    write_whole(list_path, old_list)
                elif os.path.isfile(list_path):
                    os.remove(list_path)
        except OSError:
            pass
        why = 'it was stopped' if isinstance(e, KeyboardInterrupt) else str(e)
        text = (f'the HUD in {dst} could not be replaced ({why}).\nMost often a program has one of its files open '
                '(TF2, an editor, an antivirus scan), or the disk is full. ')
        if not left:
            delete_tree(os.path.join(dst, TMP))
            raise Stopped(text + 'It is as it was before. Close it, then run the update again.') from e
        keep = [(a, b) for a, b in left if YOURS in os.path.basename(a)]
        text += 'Close it, then run the update again: it puts the HUD right.'
        for a, b in keep:
            text += f'\nYour own {b} is now {a}'
        raise Stopped(text) from e
    for d in sorted({os.path.dirname(r) for r in gone}, key=len, reverse=True):   # folders the HUD no longer has
        while d:
            try:
                os.rmdir(_at(dst, d))
            except OSError:
                break
            d = os.path.dirname(d)
    delete_tree(os.path.join(dst, TMP))
    return kept


# ------------------------------------------------------------------ one update at a time, the picks' marks
def lock(root):
    """Held until the program ends; Stopped when another update runs from this folder."""
    f = open(os.path.join(root, LOCK), 'a+b')
    try:
        if os.name == 'nt':
            import msvcrt
            f.seek(0)
            msvcrt.locking(f.fileno(), msvcrt.LK_NBLCK, 1)
        else:
            import fcntl
            fcntl.flock(f, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError as e:
        f.close()
        if e.errno in (errno.EACCES, errno.EAGAIN, errno.EDEADLK):
            raise Stopped('another update of the HUD is running from this folder. Let it finish. '
                          'Nothing was changed.') from e
        return None   # a drive without locks: go on, as before
    return f


def newest_mark(tf, prefix, known):
    """HUD Settings' picks are empty configs TF2 writes (tf/cfg/<prefix><value>.cfg): (the newest known value or None,
    [their paths]). A file with another ending, or a value this version does not know, is left alone."""
    cfg = os.path.join(tf, 'cfg') if tf else None
    found = []
    if cfg and os.path.isdir(cfg):
        for name in os.listdir(cfg):
            low = name.lower()
            if low.startswith(prefix) and low.endswith('.cfg') and low[len(prefix):-4] in known:
                path = os.path.join(cfg, name)
                try:
                    if os.path.isfile(path):
                        found.append((os.stat(path).st_mtime_ns, path, low[len(prefix):-4]))
                except OSError:
                    pass
    found.sort()
    return (found[-1][2] if found else None), [p for _, p, _ in found]


def keep_pick(store, pick, marks):
    """The pick is saved first, then its marks go; when it cannot be saved they stay for the next update."""
    try:
        write_whole(store, pick + '\n')
    except OSError as e:
        print(f'  WARNING: the pick "{pick}" could not be kept ({e}); it is used now and read again next time')
        return
    for m in marks:
        try:
            os.remove(m)
        except OSError:
            pass


if __name__ == '__main__':   # update.bat and update.sh, with the version git has downloaded (origin/main)
    try:
        make_way(os.path.dirname(HERE), sys.argv[1])
    except (OSError, subprocess.SubprocessError) as err:
        sys.exit(f'  A file of yours is where the new version needs its own, and it could not be kept ({err}).')
