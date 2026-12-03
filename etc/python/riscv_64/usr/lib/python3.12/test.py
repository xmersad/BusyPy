#!/usr/bin/env python3

import os
import sys

# Prevent the target directory from shadowing the host Python stdlib.
SCRIPT_DIR = os.path.realpath(os.path.dirname(__file__))
sys.path[:] = [
    p for p in sys.path
    if os.path.realpath(p or os.getcwd()) != SCRIPT_DIR
]

import struct
import subprocess
import importlib.util
import importlib.machinery
from pathlib import Path

ROOT = Path(__file__).resolve().parent

print("=" * 65)
print(" RISC-V Python 3.12 Compatibility Test")
print("=" * 65)

print(f"\nHost Python : {sys.version}")
print(f"Host Machine: {os.uname().machine}")
print(f"Target Path : {ROOT}")

# --------------------------------------------------
# 1. Python Bytecode Compatibility
# --------------------------------------------------

print("\n[1] PYTHON BYTECODE COMPATIBILITY")
print("-" * 65)

host_magic = importlib.util.MAGIC_NUMBER

pyc_files = list(ROOT.rglob("*.pyc"))

compatible = 0
incompatible = 0

for pyc in pyc_files:
    try:
        with open(pyc, "rb") as f:
            magic = f.read(4)

        if magic == host_magic:
            compatible += 1
        else:
            incompatible += 1
            print(f"[INCOMPATIBLE] {pyc.relative_to(ROOT)}")

    except OSError:
        pass

print(f"Total pyc files : {len(pyc_files)}")
print(f"Compatible      : {compatible}")
print(f"Incompatible    : {incompatible}")

# --------------------------------------------------
# 2. ELF Architecture Detection
# --------------------------------------------------

print("\n[2] NATIVE ELF ARCHITECTURE")
print("-" * 65)

machines = {
    3: "x86",
    40: "ARM",
    62: "x86_64",
    183: "AArch64",
    243: "RISC-V",
}

elf_files = []

for f in ROOT.rglob("*"):
    if not f.is_file():
        continue

    try:
        with open(f, "rb") as fd:
            header = fd.read(20)

        if header[:4] != b"\x7fELF":
            continue

        endian = "<" if header[5] == 1 else ">"
        machine = struct.unpack(endian + "H", header[18:20])[0]

        arch = machines.get(machine, f"Unknown ({machine})")

        elf_files.append((f, arch))

        if arch == "RISC-V":
            status = "TARGET"
        elif arch == os.uname().machine:
            status = "HOST"
        else:
            status = "FOREIGN"

        print(f"[{status:7}] {arch:12} {f.relative_to(ROOT)}")

    except (OSError, struct.error):
        pass

print(f"\nTotal ELF files: {len(elf_files)}")

# --------------------------------------------------
# 3. Python Module Import Test
# --------------------------------------------------

print("\n[3] PURE PYTHON IMPORT TEST")
print("-" * 65)

modules = [
    "abc",
    "argparse",
    "collections",
    "contextlib",
    "dataclasses",
    "enum",
    "fractions",
    "functools",
    "hashlib",
    "json",
    "logging",
    "pathlib",
    "pickle",
    "random",
    "re",
    "statistics",
    "string",
    "textwrap",
    "typing",
    "urllib",
    "uuid",
    "zipfile",
]

# Test each module in a separate interpreter process.
# This avoids contamination between import tests.

test_code = """
import sys
import importlib

target = sys.argv[1]
module = sys.argv[2]

sys.path.insert(0, target)

try:
    importlib.import_module(module)
    print("OK")
except BaseException as e:
    print(type(e).__name__ + ": " + str(e))
    sys.exit(1)
"""

success = 0
failed = 0

for module in modules:
    result = subprocess.run(
        [sys.executable, "-S", "-c", test_code,
         str(ROOT), module],
        capture_output=True,
        text=True
    )

    output = result.stdout.strip() or result.stderr.strip()

    if result.returncode == 0:
        success += 1
        print(f"[PASS] {module}")
    else:
        failed += 1
        print(f"[FAIL] {module}: {output.splitlines()[-1]}")

print(f"\nPassed: {success}")
print(f"Failed: {failed}")

# --------------------------------------------------
# 4. Native Extension Summary
# --------------------------------------------------

print("\n[4] NATIVE EXTENSION SUMMARY")
print("-" * 65)

so_files = list(ROOT.rglob("*.so"))

print(f"Native extension files: {len(so_files)}")

for f in so_files:
    print(f"  {f.relative_to(ROOT)}")

# --------------------------------------------------
# 5. Final Report
# --------------------------------------------------

print("\n" + "=" * 65)
print(" FINAL REPORT")
print("=" * 65)

print(f"Host architecture       : {os.uname().machine}")
print(f"Python version          : {sys.version.split()[0]}")
print(f"PYC compatible          : {compatible}/{len(pyc_files)}")
print(f"ELF files               : {len(elf_files)}")
print(f"Native extensions       : {len(so_files)}")
print(f"Pure Python imports     : {success}/{len(modules)}")

print("\nTest completed.")
