#!/usr/bin/env python3
"""Offline and deliberately conservative educational Terraform variable reviewer."""
import argparse
import re
from pathlib import Path

START = re.compile(r'^\s*variable\s+"([A-Za-z_][A-Za-z_0-9]*)"\s*\{\s*(?:#.*)?$')
PROPERTY = re.compile(r'^\s*(description|sensitive|type)\s*=\s*(.*?)\s*$')

def review(text):
    results = []
    name = None
    fields = {}
    for line in text.splitlines():
        if name is None:
            match = START.match(line)
            if match:
                name, fields = match.group(1), {}
        elif line.strip().startswith('}'):
            if 'description' not in fields: results.append((name, 'T001'))
            if any(word in name.lower() for word in ('password','secret','token','key')) and fields.get('sensitive','').lower() != 'true':
                results.append((name, 'T002'))
            if 'type' not in fields: results.append((name, 'T003'))
            name = None
        else:
            match = PROPERTY.match(line)
            if match: fields[match.group(1)] = match.group(2).split('#',1)[0].strip()
    if name is not None: raise ValueError('Unclosed simple variable block')
    return results

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('files',nargs='+')
    a=p.parse_args()
    issues=[]
    for file in a.files:
        try: issues.extend((file,name,rule) for name,rule in review(Path(file).read_text()))
        except (OSError,ValueError) as exc: p.error(f'{file}: {exc}')
    for file,name,rule in issues: print(f'{file}: {name}: {rule}')
    print(f'{len(issues)} finding(s)')
    return 1 if issues else 0
if __name__=='__main__': raise SystemExit(main())
