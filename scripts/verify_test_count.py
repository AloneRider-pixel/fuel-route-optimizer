"""Fail unless Django executed exactly the tests defined in router/tests.py.

`manage.py test` exits 0 on "Ran 0 tests", so a green run on its own does not
prove the suite ran. This compares the runner's own count with the number of
test methods in router/tests.py and fails on zero or on any mismatch.
"""
import re
import sys
from pathlib import Path

out_path = Path(sys.argv[1] if len(sys.argv) > 1 else "/tmp/test-output.txt")
output = out_path.read_text() if out_path.exists() else ""
match = re.search(r"Ran (\d+) tests? in", output)
ran = int(match.group(1)) if match else 0
defined = len(re.findall(r"^\s+def test_", Path("router/tests.py").read_text(), re.M))

print(f"tests defined in router/tests.py: {defined}")
print(f"tests the runner executed: {ran}")

if ran == 0:
    sys.exit("the runner executed zero tests")
if ran != defined:
    sys.exit(f"count mismatch: {defined} defined, {ran} executed")
