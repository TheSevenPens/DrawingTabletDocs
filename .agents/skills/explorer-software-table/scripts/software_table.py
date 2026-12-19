"""Generate the project tables on the "Community tablet drivers" page from DrawTabData's Software collection
(data/software/software.json).

The page keeps Seven's own sections (overview, recommendation, notes). This script owns three sections and rewrites
only those:

  ## Projects built on an existing driver   front-ends, forks, ports and patches of another project
  ## Independent drivers                    new drivers, split into ### macOS and ### Windows and Linux
  ## Older projects                         projects with no 2026 release date (OTD, Hawku, Linux Wacom, ...)

The older headings "## Projects that are UIs on top of existing drivers" and "## Projects that are drivers" are
replaced too. Every other section is left exactly as it is.

Usage (from the repo root):
  python .agents/skills/explorer-software-table/scripts/software_table.py [<page.md>] [--write]

Without --write, prints the generated sections. The page defaults to drawtab/guides/drivers/community-tablet-drivers.md.

Data comes from a local DrawTabData checkout: $DRAWTABDATA_DIR if set, otherwise a DrawTabData clone or the
data-repo submodule of a DrawTabDataExplorer clone next to this repo.
"""
import json, os, sys

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..', '..'))
DATA = os.environ.get('DRAWTABDATA_DIR') or next(
    (d for d in (os.path.join(REPO_ROOT, '..', 'DrawTabData', 'data'),
                 os.path.join(REPO_ROOT, '..', 'DrawTabDataExplorer', 'data-repo', 'data')) if os.path.isdir(d)),
    os.path.join(REPO_ROOT, '..', 'DrawTabData', 'data'))
EXPLORER = 'https://thesevenpens.github.io/DrawTabDataExplorer/'
DOCS_DRAWTAB = 'https://docs.sevenpens.com/drawtab/'
DEFAULT_PAGE = os.path.join('drawtab', 'guides', 'drivers', 'community-tablet-drivers.md')

DRIVER_KINDS = {'DRIVER', 'DRIVER_FRONTEND', 'DRIVER_PATCH'}
BUILT_ON = {'FRONTEND', 'FORK', 'PORT', 'PATCH', 'WHITE_LABEL'}
PLATFORM = {'WINDOWS': 'Windows', 'MACOS': 'macOS', 'LINUX': 'Linux', 'ANDROID': 'Android', 'IOS': 'iOS',
            'IPADOS': 'iPadOS', 'CHROMEOS': 'ChromeOS', 'WEB': 'Web'}
RELATIONSHIP = {'FRONTEND': 'Front-end for', 'FORK': 'Fork of', 'PORT': 'Port of', 'PATCH': 'Patch for',
                'DATA': 'Uses data from', 'REFERENCE': 'Uses as reference', 'WHITE_LABEL': 'White-label of'}
SHORT_BASE = {'opentabletdriver.software.opentabletdriver': 'OTD', 'linuxwacom.software.linuxwacom': 'Linux Wacom'}
MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October',
          'November', 'December']

OWNED = ['Projects built on an existing driver', 'Independent drivers', 'Older projects',
         'Projects that are UIs on top of existing drivers', 'Projects that are drivers']


def load():
    with open(os.path.join(DATA, 'software', 'software.json'), encoding='utf-8') as f:
        return [s for s in json.load(f)['Software'] if s['Kind'] in DRIVER_KINDS]


def cell(text):
    """Text that is safe inside a markdown table cell and link text."""
    return text.replace('|', '\\|').replace('[', '\\[').replace(']', '\\]').replace('\n', ' ')


def entity(s):
    return EXPLORER + 'entity/' + s['EntityId']


def month(date):
    if not date:
        return ''
    parts = date.split('-')
    return f"{MONTHS[int(parts[1]) - 1]} {parts[0]}" if len(parts) > 1 else parts[0]


def is_new(s):
    return (s.get('FirstReleaseDate') or '') >= '2026'


def built_on(s):
    return any(b['Relationship'] in BUILT_ON for b in s.get('BasedOn', []))


def platforms(s):
    return ', '.join(PLATFORM.get(p, p) for p in s['Platforms'])


def targets(s):
    out = []
    for t in s.get('Targets', []):
        label = cell(t['Label'])
        if t.get('TabletEntityId'):
            label = f"[{label}]({EXPLORER}entity/{t['TabletEntityId']})"
        if t.get('Tested') == 'LISTED':
            label += ' (untested)'
        out.append(label)
    if s.get('TargetScope') == 'ALL_OF_BASE':
        bases = [b['SoftwareId'] for b in s.get('BasedOn', [])]
        base = next((b for b in bases if b in SHORT_BASE), bases[0] if bases else '')
        out.append(f"all {SHORT_BASE.get(base, base.split('.')[-1])}-supported tablets")
    if not out and s.get('TargetNote'):
        out.append(cell(s['TargetNote']))
    text = ', '.join(out)
    return text[:1].upper() + text[1:]


def based_on(s, by_id):
    parts = []
    for b in s.get('BasedOn', []):
        other = by_id.get(b['SoftwareId'])
        name = cell(other['Name']) if other else b['SoftwareId']
        parts.append(f"{RELATIONSHIP[b['Relationship']]} [{name}]({EXPLORER}entity/{b['SoftwareId']})")
    return '; '.join(parts)


def source(s):
    if s.get('RepoURL'):
        return f"[GitHub]({s['RepoURL']})" if 'github.com/' in s['RepoURL'] else f"[Source]({s['RepoURL']})"
    if s.get('HomepageURL'):
        return f"[Site]({s['HomepageURL']})"
    return ''


def docs_link(s, page):
    """Seven's notes page for the project, if it isn't the page being generated: a relative .md path for a page in
    this space, the full URL otherwise."""
    url = s.get('DocsPage') or ''
    if not url:
        return ''
    rel = url[len(DOCS_DRAWTAB):] if url.startswith(DOCS_DRAWTAB) else None
    if rel is None:
        return url
    target = os.path.join(REPO_ROOT, 'drawtab', *rel.split('/')) + '.md'
    if os.path.abspath(target) == os.path.abspath(page) or not os.path.exists(target):
        return '' if os.path.abspath(target) == os.path.abspath(page) else url
    return os.path.relpath(target, os.path.dirname(os.path.abspath(page))).replace(os.sep, '/')


def table(rows, by_id, with_based_on):
    head = ['Project', 'Platforms', 'Target tablets'] + (['Built on'] if with_based_on else []) + ['Date', 'Notes']
    lines = ['| ' + ' | '.join(head) + ' |', '| ' + ' | '.join('---' for _ in head) + ' |']
    for s in sorted(rows, key=lambda s: (s.get('FirstReleaseDate') or '', s['Name'].lower())):
        project = f"[**{cell(s['Name'])}**]({entity(s)}) by {cell(s['Publisher'])}"
        if source(s):
            project += f" ({source(s)})"
        row = [project, platforms(s), targets(s)] + ([based_on(s, by_id)] if with_based_on else [])
        row += [month(s.get('FirstReleaseDate')), cell(s.get('Notes', ''))]
        lines.append('| ' + ' | '.join(row) + ' |')
    return '\n'.join(lines)


def generate(software, page):
    by_id = {s['EntityId']: s for s in software}
    new = [s for s in software if is_new(s)]
    built = [s for s in new if built_on(s)]
    independent = [s for s in new if not built_on(s)]
    mac = [s for s in independent if s['Platforms'] == ['MACOS']]
    other = [s for s in independent if s['Platforms'] != ['MACOS']]
    older = sorted((s for s in software if not is_new(s)), key=lambda s: s['Name'].lower())
    intro = (f"These tables are generated from DrawTabData. To sort and filter them, or to see license, tech stack "
             f"and AI-assistance details, use the [Software list in the DrawTabData Explorer]({EXPLORER}software).")
    out = [
        '## Projects built on an existing driver', '',
        intro, '',
        'Front-ends, forks, ports and patches of another project. These are not new drivers.', '',
        table(built, by_id, True), '',
        '## Independent drivers', '',
        'New drivers that do their own tablet input handling. Some reuse device data or use another driver as a '
        'reference.', '',
        '### macOS', '',
        table(mac, by_id, False), '',
        '### Windows and Linux', '',
        table(other, by_id, False), '',
        '## Older projects', '',
    ]
    for s in older:
        link = docs_link(s, page) or s.get('HomepageURL') or s.get('RepoURL') or entity(s)
        notes = f" {s['Notes']}" if s.get('Notes') else ''
        out.append(f"* [{s['Name']}]({link}) by {s['Publisher']} - {platforms(s)}.{notes} ([Explorer]({entity(s)}))")
    return '\n'.join(out) + '\n'


def sections(text):
    """Split a page into (heading, lines) chunks at level-2 headings, ignoring fenced code blocks."""
    chunks, current, fenced = [(None, [])], None, False
    for line in text.split('\n'):
        if line.lstrip().startswith('```'):
            fenced = not fenced
        if not fenced and line.startswith('## '):
            chunks.append((line[3:].strip(), []))
        chunks[-1][1].append(line)
    return chunks


def write(page, generated):
    with open(page, encoding='utf-8') as f:
        text = f.read()
    out, placed = [], False
    for heading, lines in sections(text):
        if heading in OWNED:
            if not placed:
                out.append(generated.rstrip('\n') + '\n')
                placed = True
            continue
        out.append('\n'.join(lines).rstrip('\n') + '\n')
    if not placed:
        out.append(generated)
    result = '\n'.join(chunk.rstrip('\n') + '\n' for chunk in out if chunk.strip())
    with open(page, 'w', encoding='utf-8', newline='\n') as f:
        f.write(result)


def main(argv):
    args = [a for a in argv if not a.startswith('--')]
    page = args[0] if args else os.path.join(REPO_ROOT, DEFAULT_PAGE)
    generated = generate(load(), page)
    if '--write' in argv:
        write(page, generated)
        print(f'Wrote {page}')
    else:
        print(generated)


if __name__ == '__main__':
    main(sys.argv[1:])
