#!/usr/bin/env python3
"""Verify the audited source inventory, section migration and reference prefixes.

The audited maps keep the names they were written with (ctf-web, solve-challenge,
docs/...). `map_path` and `renamed` translate those names to the jstack layout, so
the original evidence stays byte-identical and still proves nothing was lost.
"""
from __future__ import annotations
import hashlib
import json
import posixpath
import re
import zipfile
from pathlib import Path

CATEGORIES = ('ai-ml', 'common', 'crypto', 'forensics', 'malware', 'misc', 'osint', 'pwn', 'reverse', 'web')
SHARED = ('docs', 'scripts', 'schemas', 'knowledge', 'prompts')
WRITING = '../core/skills/technical-writing'
OLD_NAME = re.compile(r'(?<![A-Za-z0-9-])ctf-(' + '|'.join(CATEGORIES) + r')(?![A-Za-z0-9-])')
RELATIVE = re.compile(r'(?<![A-Za-z0-9_./-])(?:\.\./)+[A-Za-z0-9_./-]*')
EXACT = {
    'ctf-writeup/SKILL.md': WRITING + '/references/ctf-writeup.md',
    'ctf-writeup/triage-reference.md': WRITING + '/references/ctf-writeup-template.md',
    'ctf-writeup': WRITING,
    'prompts/solve-challenge.md': 'skills/common/prompts/slopctf.md',
    'find-skills/SKILL.md': '../core/skills/find-skills/SKILL.md',
    '.gitattributes': '../.gitattributes', '.gitignore': '../.gitignore', 'install.sh': '../install.sh',
    '.github/workflows/validate.yml': '../.github/workflows/validate.yml',
    '.pre-commit-config.yaml': '../.pre-commit-config.yaml',
}

def map_path(old: str) -> str:
    """Map a pre-jstack repository path to its path relative to jstack's ctf/ folder."""
    if old in EXACT:
        return EXACT[old]
    head, _, rest = old.partition('/')
    tail = '/' + rest if rest else ''
    if old.startswith('knowledge/migration'):
        return old.removeprefix('knowledge/')
    if head == 'solve-challenge':
        return 'skills/slopctf' + tail
    if head.startswith('ctf-') and head[4:] in CATEGORIES:
        return 'skills/' + head[4:] + tail
    if head == 'prompts' and rest.startswith('ctf-'):
        return 'skills/common/prompts/' + rest[4:]
    if head in SHARED:
        return 'skills/common/' + old
    return old

def renamed(text: str, old_file: str) -> str:
    """Rewrite old skill names and relative links as they read in the new location."""
    old_dir, new_dir = posixpath.dirname(old_file), posixpath.dirname(map_path(old_file))
    def link(match):
        token = match[0]
        target = posixpath.normpath(posixpath.join(old_dir, token))
        if target.startswith('..') or map_path(target) == target and target not in {'README.md', 'NOTICE.md'}:
            return token
        moved = posixpath.relpath(map_path(target), new_dir or '.')
        return moved + '/' if token.endswith('/') else moved
    text = RELATIVE.sub(link, text)
    text = OLD_NAME.sub(r'\1', text)
    return text.replace('solve-challenge', 'slopctf')

def normalized(data: bytes) -> bytes:
    return data.replace(b'\r\n', b'\n')

def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()

def sections(text: str):
    starts=[];fence=None;offset=0
    for line in text.splitlines(keepends=True):
        mark=re.match(r'^\s*(`{3,}|~{3,})',line)
        if mark:
            fence=None if fence==mark[1][0] else (mark[1][0] if fence is None else fence)
        if not fence and line.startswith('## '):
            starts.append((offset,line.strip()))
        offset+=len(line)
    for i,(start,title) in enumerate(starts):
        yield title,text[start:starts[i+1][0] if i+1<len(starts) else len(text)]

def verify_v2(root: Path, manifest: dict) -> list[str]:
    errors=[]
    def at(old: str) -> Path:
        return root/map_path(old)
    for entry in manifest['audited_metadata']:
        path=at(entry['path'])
        if not path.is_file() or digest(normalized(path.read_bytes()))!=entry['sha256']:
            errors.append('audited migration metadata changed: '+entry['path'])
    archive=at(manifest['archive']['path'])
    if not archive.is_file() or digest(archive.read_bytes())!=manifest['archive']['sha256']:
        errors.append('original baseline archive missing or altered')
        return errors
    mapping=json.loads(at(manifest['section_map']).read_text(encoding='utf-8'))
    files=json.loads(at(manifest['file_map']).read_text(encoding='utf-8'))
    baseline=json.loads(at('knowledge/migration/baseline.json').read_text(encoding='utf-8'))
    expected={row['path'] for row in baseline['files']}
    actual={row['old_path'] for row in files}
    if actual!=expected or len(files)!=manifest['original_file_count']:
        errors.append('original file inventory is incomplete or duplicated')
    with zipfile.ZipFile(archive) as original:
        for row in files:
            if row['old_path'] not in original.namelist() or digest(original.read(row['old_path']))!=row['original_git_blob_sha256']:
                errors.append('source snapshot mismatch: '+row['old_path'])
            if not at(row['destination']).is_file() or not row.get('reason') or row['status'] in {'missing','review-required'}:
                errors.append('unaccounted original file: '+row['old_path'])
        for row in mapping:
            source=normalized(original.read(row['old_path'])).decode('utf-8')
            matches=[body for title,body in sections(source) if title==row['heading'] and digest(body.encode())==row['original_text_sha256']]
            if len(matches)!=1:
                errors.append('original section provenance mismatch: '+row['heading'])
                continue
            destination=at(row['destination'])
            if not destination.is_file():
                errors.append('missing section destination: '+row['destination'])
            elif row['status']=='relocated':
                if renamed(matches[0].strip(),row['destination']) not in destination.read_text(encoding='utf-8'):
                    errors.append('relocated knowledge missing/altered: '+row['old_path']+' '+row['heading'])
            elif row['status'] not in {'corrected','superseded'} or not row.get('reason'):
                errors.append('unexplained section removal: '+row['heading'])
    for row in manifest['protected_files']:
        path=at(row['path'])
        # Files whose links or skill names changed carry the hash of their renamed text.
        length=row.get('renamed_byte_length',row['protected_original_byte_length'])
        expected_hash=row.get('renamed_prefix_sha256',row['protected_prefix_sha256'])
        if not path.is_file():
            errors.append('missing protected reference: '+row['path'])
            continue
        data=normalized(path.read_bytes())
        if len(data)<length or digest(data[:length])!=expected_hash:
            errors.append('audited reference prefix changed: '+row['path'])
    return errors
