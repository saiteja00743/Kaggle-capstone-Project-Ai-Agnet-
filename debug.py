
import re

# Read the current broken app.py
with open('app.py', 'r', encoding='utf-8') as f:
    content = f.read()

# Check the structure
lines = content.split('\n')
print(f"Total lines: {len(lines)}")

# Find the CSS string boundaries
for i, line in enumerate(lines):
    if 'CSS = """' in line or 'THEME_JS = """' in line or '"""' in line:
        print(f"Line {i+1}: {repr(line[:80])}")
