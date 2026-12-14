#!/usr/bin/env python3
"""Make a built wsjtx.app self-contained on macOS.

Run it after `macdeployqt` (which copies the Qt frameworks and plugins for the
main executable). It walks every Mach-O file in the bundle, copies any library
that still lives outside the bundle (Homebrew: Boost, FFTW, gfortran, libusb,
Qt for the helper programs like jt9) into Contents/Frameworks, and rewrites the
references so they point inside the bundle. It exits with an error if any
reference to an outside library is left.

Usage: bundle_deps.py path/to/wsjtx.app [extra library dir ...]
"""
import os
import re
import shutil
import subprocess
import sys

SYSTEM_PREFIXES = ("/usr/lib/", "/System/")


def run(*args):
    return subprocess.run(args, check=True, capture_output=True, text=True).stdout


def is_macho(path):
    if os.path.islink(path) or not os.path.isfile(path):
        return False
    with open(path, "rb") as f:
        magic = f.read(4)
    return magic in (b"\xcf\xfa\xed\xfe", b"\xca\xfe\xba\xbe", b"\xce\xfa\xed\xfe")


def deps(path):
    out = run("otool", "-L", path).splitlines()[1:]
    refs = [line.strip().split(" (")[0] for line in out]
    # For a dylib, the first entry is its own install name.
    own = run("otool", "-D", path).splitlines()[1:]
    own = own[0].strip() if own else None
    return [r for r in refs if r != own]


def rpaths(path):
    out = run("otool", "-l", path)
    return re.findall(r"cmd LC_RPATH\n\s+cmdsize \d+\n\s+path (.+?) \(offset", out)


def resolve(ref, loader, real_loader, extra_dirs):
    """Return the real file an outside reference points to, or None."""
    if ref.startswith("@rpath/"):
        name = ref[len("@rpath/"):]
        candidates = []
        for rp in rpaths(real_loader):
            rp = rp.replace("@loader_path", os.path.dirname(real_loader))
            rp = rp.replace("@executable_path", os.path.dirname(real_loader))
            candidates.append(os.path.join(rp, name))
        candidates.append(os.path.join(os.path.dirname(real_loader), name))
        candidates += [os.path.join(d, name) for d in extra_dirs]
        for c in candidates:
            if os.path.exists(c):
                return os.path.realpath(c)
        return None
    if ref.startswith("@"):
        return None  # already relative to the bundle
    if ref.startswith(SYSTEM_PREFIXES):
        return None
    return os.path.realpath(ref) if os.path.exists(ref) else ref


def main():
    app = os.path.abspath(sys.argv[1])
    extra_dirs = sys.argv[2:]
    contents = os.path.join(app, "Contents")
    fw_dir = os.path.join(contents, "Frameworks")
    os.makedirs(fw_dir, exist_ok=True)

    # Where each bundled library came from: real path -> path inside the bundle.
    origin = {}
    queue = []
    for root, _, files in os.walk(contents):
        for name in files:
            p = os.path.join(root, name)
            if is_macho(p):
                queue.append((p, p))

    done = set()
    missing = []
    while queue:
        path, real = queue.pop()
        if path in done:
            continue
        done.add(path)
        os.chmod(path, os.stat(path).st_mode | 0o200)
        for ref in deps(path):
            if ref.startswith(("@executable_path", "@loader_path")):
                continue
            src = resolve(ref, path, real, extra_dirs)
            if src is None:
                if ref.startswith("@rpath/") and not os.path.exists(
                        os.path.join(fw_dir, ref[len("@rpath/"):])):
                    missing.append(f"{path}: {ref}")
                continue
            if not os.path.exists(src):
                missing.append(f"{path}: {ref}")
                continue

            m = re.match(r"(.*/([^/]+\.framework))/(.*)", src)
            if m:  # a framework: copy the whole .framework once
                fw_src, fw_name, inner = m.groups()
                dest = os.path.join(fw_dir, fw_name, inner)
                if not os.path.exists(os.path.join(fw_dir, fw_name)):
                    shutil.copytree(fw_src, os.path.join(fw_dir, fw_name),
                                    symlinks=True,
                                    ignore=shutil.ignore_patterns("Headers", "*.prl"))
                rel = f"{fw_name}/{inner}"
            else:
                rel = os.path.basename(src)
                dest = os.path.join(fw_dir, rel)
                if not os.path.exists(dest):
                    shutil.copy2(src, dest)
                    os.chmod(dest, 0o755)
            dest = os.path.realpath(dest)
            if dest not in origin:
                origin[dest] = src
                run("install_name_tool", "-id", f"@rpath/{rel}", dest)
                queue.append((dest, src))

            # Libraries inside Frameworks find each other relative to
            # themselves; executables and plugins go through Contents/MacOS.
            here = os.path.dirname(os.path.realpath(path))
            if here.startswith(os.path.realpath(fw_dir)):
                new = "@loader_path/" + os.path.relpath(os.path.join(fw_dir, rel), here)
            else:
                new = f"@executable_path/../Frameworks/{rel}"
            run("install_name_tool", "-change", ref, new, path)

    # Final check: nothing outside the bundle or the system may remain.
    left = []
    for root, _, files in os.walk(contents):
        for name in files:
            p = os.path.join(root, name)
            if not is_macho(p):
                continue
            for ref in deps(p):
                if ref.startswith("@") or ref.startswith(SYSTEM_PREFIXES):
                    continue
                left.append(f"{p}: {ref}")
    for line in missing + left:
        print("NOT BUNDLED:", line, file=sys.stderr)
    print(f"bundled {len(origin)} libraries into {fw_dir}")
    sys.exit(1 if (missing or left) else 0)


if __name__ == "__main__":
    main()
