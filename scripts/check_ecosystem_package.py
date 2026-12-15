#!/usr/bin/env python3
"""Consistency checker for the EoS ecosystem architecture package.

Checks, relative to a repository root (default: the repository that contains
this script):

* docs/ecosystem/backlog/ecosystem-backlog.yaml parses, item ids are unique,
  every item has the required fields, every depends_on target exists and the
  dependency graph is acyclic;
* every EB:Bnn, EInn, ESnn, ECnn and ADR-2nn referenced in docs/ecosystem/*.md
  and decisions/*.md exists in the backlog, the contract index or decisions/
  (a split parent such as EB:B02 is accepted when EB:B02a exists; the ADR
  register may name its next free number and unallocated ranges);
* docs/ecosystem/contracts/contract-index.csv has the agreed columns and
  unique EC ids;
* every inline diagram between "<!-- diagram: diagrams/X.mmd -->" and
  "<!-- /diagram -->" equals its .mmd file;
* every Mermaid source passes a structural lint (diagram type on the first
  line, balanced brackets and quotes per line, balanced subgraph/end);
* every decisions/ADR-2nn-*.md has Status, Context, Decision, Consequences,
  Ratification and Verification headings;
* the baseline capability register has 292 entries and the flow matrix 34 rows;
* in docs/ecosystem/architecture.md, the gate roadmap table (the table with an
  "Integration items" column) lists, in every row whose first cell starts with a
  gate label (G0-G9, X1-X4 or "Early engineering release lane"), exactly the
  backlog items whose `gates` field names that gate, and every gate used in the
  backlog has such a row;
* relative Markdown links (and their #anchors) resolve.

Exit codes: 0 no violations, 1 violations found, 2 usage error.

Only the Python standard library is required. PyYAML is used when installed;
otherwise a small parser for the block-style YAML subset used by the backlog
is used instead.
"""

from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from pathlib import Path

try:  # optional dependency
    import yaml  # type: ignore
except ImportError:  # pragma: no cover - exercised only without PyYAML
    yaml = None

ECO = Path("docs") / "ecosystem"
BACKLOG = ECO / "backlog" / "ecosystem-backlog.yaml"
CONTRACTS = ECO / "contracts" / "contract-index.csv"
REGISTER = ECO / "baseline" / "capability-register.json"
ARCHITECTURE = ECO / "architecture.md"
FLOWS = ECO / "baseline" / "flow-matrix.csv"
DECISIONS = Path("decisions")

REQUIRED_ITEM_FIELDS = (
    "id", "title", "status", "priority", "owner_role", "owner_repo", "backup_owner",
    "gates", "depends_on", "adr_refs", "contract_refs", "increment", "source_refs",
    "acceptance_criteria", "evidence", "github_issue",
)
CONTRACT_COLUMNS = [
    "id", "contract", "producer", "consumer", "authority", "current_schema_ref",
    "ref_kind", "artifact", "minimum_semantics", "negative_test", "backlog_refs",
]
REF_KINDS = {"existing", "draft", "none"}
ADR_HEADINGS = ("Status", "Context", "Decision", "Consequences", "Ratification", "Verification")
REGISTER_ENTRIES = 292
FLOW_ROWS = 34

MERMAID_TYPES = (
    "flowchart", "graph", "sequenceDiagram", "classDiagram", "stateDiagram",
    "stateDiagram-v2", "erDiagram", "gantt", "pie", "journey", "gitGraph",
    "mindmap", "timeline", "quadrantChart", "requirementDiagram", "C4Context",
)

MARK_RE = re.compile(r"^<!-- diagram: (diagrams/[A-Za-z0-9._/-]+\.mmd) -->\s*$")
END_MARK = "<!-- /diagram -->"
REF_RE = re.compile(r"(?<![A-Za-z0-9-])(EB:B\d{2}[a-z]?|EI\d{2}[a-z]?|ES\d{2}|EC\d{2}|ADR-2\d{2})(?![A-Za-z0-9])")
LINK_RE = re.compile(r"(?<!!)\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)|!\[[^\]]*\]\(([^)\s]+)\)")
HEADING_RE = re.compile(r"^(#{1,6})\s+(.*?)\s*#*\s*$")
NEXT_FREE_RE = re.compile(r"(?:next free number is|that is) \*\*ADR-(\d{3})\*\*")
ITEM_RE = re.compile(r"(?<![A-Za-z0-9:-])(EB:B\d{2}[a-z]?|EI\d{2}[a-z]?)(?:\s*[\u2013-]\s*(EB:B\d{2}[a-z]?|EI\d{2}[a-z]?))?(?![A-Za-z0-9])")
GATE_LABEL_RE = re.compile(r"^(?:(X1\s*[\u2013-]\s*X4)|(G\d|X\d)(?![0-9])|(Early engineering release lane))")
GATE_COLUMN = "integration items"


# --------------------------------------------------------------------------
# Minimal YAML subset parser (block style as written by PyYAML's dumper)
# --------------------------------------------------------------------------

class MiniYamlError(ValueError):
    pass


def _scalar(text: str):
    t = text.strip()
    if t in ("", "~", "null", "Null", "NULL"):
        return None
    if t in ("true", "True"):
        return True
    if t in ("false", "False"):
        return False
    if t == "[]":
        return []
    if t == "{}":
        return {}
    if t.startswith("[") and t.endswith("]"):
        return [_scalar(x) for x in _split_flow(t[1:-1])]
    if len(t) >= 2 and t[0] == t[-1] == "'":
        return t[1:-1].replace("''", "'")
    if len(t) >= 2 and t[0] == t[-1] == '"':
        body = t[1:-1]
        for a, b in (("\\\\", "\x00"), ('\\"', '"'), ("\\n", "\n"), ("\\t", "\t"), ("\x00", "\\")):
            body = body.replace(a, b)
        return body
    if re.fullmatch(r"[-+]?\d+", t):
        return int(t)
    return t


def _split_flow(body: str) -> list[str]:
    parts, cur, quote = [], "", ""
    for ch in body:
        if quote:
            cur += ch
            if ch == quote:
                quote = ""
        elif ch in "'\"":
            quote = ch
            cur += ch
        elif ch == ",":
            parts.append(cur)
            cur = ""
        else:
            cur += ch
    if cur.strip():
        parts.append(cur)
    return [p.strip() for p in parts]


def _split_key(content: str):
    """Return (key, rest) when content is 'key: rest' or 'key:', else None."""
    if content.startswith(("'", '"')):
        q = content[0]
        end = content.find(q, 1)
        while end != -1 and q == "'" and content[end + 1:end + 2] == "'":
            end = content.find(q, end + 2)
        if end == -1 or not content[end + 1:].startswith(":"):
            return None
        key, rest = _scalar(content[:end + 1]), content[end + 2:]
    else:
        m = re.match(r"^([^\s:#'\"\[\]{},][^:#]*?):(\s|$)", content)
        if not m:
            return None
        key, rest = m.group(1).strip(), content[m.end(1) + 1:]
    if rest and not rest.startswith(" "):
        return None
    return key, rest.strip()


class _Lines:
    def __init__(self, text: str):
        self.items: list[tuple[int, str, int]] = []
        for no, raw in enumerate(text.split("\n"), 1):
            stripped = raw.strip()
            if not stripped or stripped.startswith("#") or stripped in ("---", "..."):
                continue
            self.items.append((len(raw) - len(raw.lstrip(" ")), raw.rstrip(), no))
        self.pos = 0

    def peek(self):
        return self.items[self.pos] if self.pos < len(self.items) else None


def _quote_end(text: str) -> int:
    """Index of the closing quote of a quoted scalar that starts text, or -1."""
    q, i = text[0], 1
    while i < len(text):
        ch = text[i]
        if q == '"' and ch == "\\":
            i += 2
            continue
        if ch == q:
            if q == "'" and text[i + 1:i + 2] == "'":
                i += 2
                continue
            return i
        i += 1
    return -1


def _value(lines: _Lines, rest: str, col: int, parent_indent: int):
    """Parse the value after 'key:' or '- '. col is the column of the key or dash."""
    if rest in ("|", "|-", ">", ">-"):
        out = []
        while (nxt := lines.peek()) and nxt[0] > col:
            out.append(nxt[1].strip())
            lines.pos += 1
        return ("\n" if rest.startswith("|") else " ").join(out)
    if rest == "":
        nxt = lines.peek()
        if nxt is None:
            return None
        if nxt[0] > col:
            return _block(lines, nxt[0])
        if nxt[0] == parent_indent and (nxt[1].lstrip().startswith("- ") or nxt[1].strip() == "-"):
            return _block(lines, nxt[0])
        return None
    text = rest
    if text[0] in "'\"":
        while _quote_end(text) == -1:
            nxt = lines.peek()
            if nxt is None:
                raise MiniYamlError("unterminated quoted scalar")
            text += " " + nxt[1].strip()
            lines.pos += 1
        return _scalar(text)
    if text[0] not in "[{":
        while (nxt := lines.peek()) and nxt[0] > col:
            text += " " + nxt[1].strip()
            lines.pos += 1
    return _scalar(text)


def _block(lines: _Lines, indent: int):
    first = lines.peek()
    if first is None:
        return None
    if first[1].lstrip().startswith("- ") or first[1].strip() == "-":
        out = []
        while (cur := lines.peek()) and cur[0] == indent and (cur[1].lstrip().startswith("- ") or cur[1].strip() == "-"):
            lines.pos += 1
            content = cur[1].strip()[2:].strip() if cur[1].strip() != "-" else ""
            kv = _split_key(content)
            if kv is not None:
                out.append(_mapping(lines, indent + 2, first_pair=kv))
            else:
                out.append(_value(lines, content, indent, indent))
        return out
    return _mapping(lines, indent)


def _mapping(lines: _Lines, indent: int, first_pair=None):
    out: dict = {}
    if first_pair is not None:
        key, rest = first_pair
        out[key] = _value(lines, rest, indent, indent)
    while (cur := lines.peek()) and cur[0] == indent and not cur[1].lstrip().startswith("- "):
        kv = _split_key(cur[1].strip())
        if kv is None:
            raise MiniYamlError(f"line {cur[2]}: expected 'key: value'")
        lines.pos += 1
        key, rest = kv
        if key in out:
            raise MiniYamlError(f"line {cur[2]}: duplicate key {key!r}")
        out[key] = _value(lines, rest, indent, indent)
    return out


def mini_yaml_load(text: str):
    lines = _Lines(text)
    first = lines.peek()
    if first is None:
        return None
    result = _block(lines, first[0])
    left = lines.peek()
    if left is not None:
        raise MiniYamlError(f"line {left[2]}: unexpected indentation")
    return result


def load_yaml(path: Path):
    text = path.read_text(encoding="utf-8")
    if yaml is not None:
        return yaml.safe_load(text)
    return mini_yaml_load(text)


# --------------------------------------------------------------------------
# Helpers
# --------------------------------------------------------------------------

def rel(root: Path, path: Path) -> str:
    try:
        return path.relative_to(root).as_posix()
    except ValueError:
        return path.as_posix()


def strip_code(text: str) -> list[str]:
    """Return lines with fenced blocks blanked and inline code removed."""
    out, fence = [], None
    for line in text.split("\n"):
        m = re.match(r"^\s*(```|~~~)", line)
        if fence:
            if m and line.strip().startswith(fence):
                fence = None
            out.append("")
            continue
        if m:
            fence = m.group(1)
            out.append("")
            continue
        out.append(re.sub(r"`[^`]*`", "", line))
    return out


def github_slug(heading: str) -> str:
    text = re.sub(r"`([^`]*)`", r"\1", heading)
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"<[^>]+>", "", text)
    text = text.strip().lower()
    text = re.sub(r"[^\w\- ]", "", text)
    return text.replace(" ", "-")


def anchors_of(path: Path, cache: dict) -> set[str]:
    if path not in cache:
        seen: dict[str, int] = {}
        found = set()
        for line in strip_code(path.read_text(encoding="utf-8")):
            m = HEADING_RE.match(line)
            if not m:
                continue
            slug = github_slug(m.group(2))
            n = seen.get(slug, 0)
            seen[slug] = n + 1
            found.add(slug if n == 0 else f"{slug}-{n}")
        for m in re.finditer(r"<a\s+(?:name|id)=\"([^\"]+)\"", path.read_text(encoding="utf-8")):
            found.add(m.group(1))
        cache[path] = found
    return cache[path]


def markdown_files(root: Path) -> list[Path]:
    files = sorted((root / ECO).rglob("*.md")) if (root / ECO).is_dir() else []
    if (root / DECISIONS).is_dir():
        files += sorted((root / DECISIONS).glob("*.md"))
    return files


def top_level_docs(root: Path) -> list[Path]:
    files = sorted((root / ECO).glob("*.md")) if (root / ECO).is_dir() else []
    if (root / DECISIONS).is_dir():
        files += sorted((root / DECISIONS).glob("*.md"))
    return files


# --------------------------------------------------------------------------
# Checks
# --------------------------------------------------------------------------

def check_backlog(root: Path, errors: list[str]) -> tuple[set[str], set[str]]:
    path = root / BACKLOG
    where = rel(root, path)
    if not path.is_file():
        errors.append(f"{where}: missing")
        return set(), set()
    try:
        data = load_yaml(path)
    except Exception as exc:  # noqa: BLE001 - report any parser failure
        errors.append(f"{where}: does not parse: {exc}")
        return set(), set()
    if not isinstance(data, dict) or not isinstance(data.get("items"), list):
        errors.append(f"{where}: top level must be a mapping with an 'items' list")
        return set(), set()
    ids: list[str] = []
    graph: dict[str, list[str]] = {}
    for index, item in enumerate(data["items"]):
        if not isinstance(item, dict):
            errors.append(f"{where}: items[{index}] is not a mapping")
            continue
        item_id = str(item.get("id", f"items[{index}]"))
        missing = [f for f in REQUIRED_ITEM_FIELDS if f not in item]
        if missing:
            errors.append(f"{where}: {item_id}: missing fields: {', '.join(missing)}")
        ids.append(item_id)
        deps = item.get("depends_on") or []
        if not isinstance(deps, list):
            errors.append(f"{where}: {item_id}: depends_on must be a list")
            deps = []
        graph[item_id] = [str(d) for d in deps]
    seen: set[str] = set()
    for item_id in ids:
        if item_id in seen:
            errors.append(f"{where}: duplicate id {item_id}")
        seen.add(item_id)
    for item_id, deps in graph.items():
        for dep in deps:
            if dep not in seen:
                errors.append(f"{where}: {item_id}: depends_on {dep} does not exist")
    cycle = find_cycle(graph)
    if cycle:
        errors.append(f"{where}: dependency cycle: {' -> '.join(cycle)}")
    increments = set()
    for inc in data.get("increments") or []:
        if isinstance(inc, dict) and "id" in inc:
            increments.add(str(inc["id"]))
    return seen, increments


def find_cycle(graph: dict[str, list[str]]) -> list[str]:
    white, grey, black = 0, 1, 2
    color = {n: white for n in graph}
    stack: list[str] = []

    def visit(node: str) -> list[str]:
        color[node] = grey
        stack.append(node)
        for dep in graph.get(node, []):
            if dep not in color:
                continue
            if color[dep] == grey:
                return stack[stack.index(dep):] + [dep]
            if color[dep] == white:
                found = visit(dep)
                if found:
                    return found
        stack.pop()
        color[node] = black
        return []

    for node in graph:
        if color[node] == white:
            found = visit(node)
            if found:
                return found
    return []


def check_contracts(root: Path, errors: list[str], backlog_ids: set[str]) -> set[str]:
    path = root / CONTRACTS
    where = rel(root, path)
    if not path.is_file():
        errors.append(f"{where}: missing")
        return set()
    with path.open(encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        if reader.fieldnames != CONTRACT_COLUMNS:
            errors.append(f"{where}: columns {reader.fieldnames} != {CONTRACT_COLUMNS}")
            return set()
        ids: set[str] = set()
        for line_no, row in enumerate(reader, 2):
            cid = (row.get("id") or "").strip()
            if not re.fullmatch(r"EC\d{2}", cid):
                errors.append(f"{where}:{line_no}: bad contract id {cid!r}")
            if cid in ids:
                errors.append(f"{where}:{line_no}: duplicate contract id {cid}")
            ids.add(cid)
            if row.get("ref_kind") not in REF_KINDS:
                errors.append(f"{where}:{line_no}: ref_kind {row.get('ref_kind')!r} not in {sorted(REF_KINDS)}")
            for ref in (row.get("backlog_refs") or "").split():
                if backlog_ids and ref not in backlog_ids:
                    errors.append(f"{where}:{line_no}: backlog_refs {ref} does not exist")
    return ids


def adr_numbers(root: Path) -> tuple[set[str], set[str]]:
    found, allowed = set(), set()
    directory = root / DECISIONS
    if directory.is_dir():
        for path in directory.glob("ADR-2[0-9][0-9]-*.md"):
            found.add(path.name[:7])
        readme = directory / "README.md"
        if readme.is_file():
            for m in NEXT_FREE_RE.finditer(readme.read_text(encoding="utf-8")):
                allowed.add(f"ADR-{m.group(1)}")
    return found, allowed


def check_references(root: Path, errors: list[str], backlog_ids: set[str], increments: set[str],
                     contract_ids: set[str]) -> None:
    adrs, next_free = adr_numbers(root)
    for path in top_level_docs(root):
        for line_no, line in enumerate(path.read_text(encoding="utf-8").split("\n"), 1):
            for ref in REF_RE.findall(line):
                if ref.startswith(("EB:", "EI")):
                    ok = ref in backlog_ids or (ref + "a") in backlog_ids
                elif ref.startswith("ES"):
                    ok = ref in increments
                elif ref.startswith("EC"):
                    ok = ref in contract_ids
                else:
                    # the register may name the next free number and unallocated gaps
                    ok = ref in adrs or ref in next_free or "unallocated" in line
                if not ok:
                    errors.append(f"{rel(root, path)}:{line_no}: reference {ref} does not exist")


def check_diagrams(root: Path, errors: list[str]) -> None:
    for path in markdown_files(root):
        lines = path.read_text(encoding="utf-8").split("\n")
        where = rel(root, path)
        index = 0
        while index < len(lines):
            m = MARK_RE.match(lines[index])
            if not m:
                index += 1
                continue
            source = path.parent / m.group(1)
            try:
                end = lines.index(END_MARK, index + 1)
            except ValueError:
                errors.append(f"{where}:{index + 1}: diagram marker without {END_MARK}")
                break
            body = lines[index + 1:end]
            try:
                start = body.index("```mermaid")
                stop = body.index("```", start + 1)
            except ValueError:
                errors.append(f"{where}:{index + 1}: no ```mermaid block between diagram markers")
                index = end + 1
                continue
            inline = "\n".join(body[start + 1:stop])
            if not source.is_file():
                errors.append(f"{where}:{index + 1}: diagram source {m.group(1)} does not exist")
            elif source.read_text(encoding="utf-8").rstrip("\n") != inline.rstrip("\n"):
                errors.append(f"{where}:{index + 1}: inline diagram differs from {m.group(1)}")
            index = end + 1


def lint_mermaid(text: str) -> list[str]:
    problems = []
    lines = text.split("\n")
    meaningful = [(n, l) for n, l in enumerate(lines, 1) if l.strip() and not l.strip().startswith("%%")]
    if not meaningful:
        return ["empty diagram"]
    first = meaningful[0][1].strip().split()[0]
    if first not in MERMAID_TYPES:
        problems.append(f"line {meaningful[0][0]}: first line is not a diagram type ({first!r})")
    depth = 0
    pairs = {")": "(", "]": "[", "}": "{"}
    for line_no, line in meaningful:
        if line.count('"') % 2:
            problems.append(f"line {line_no}: unbalanced double quotes")
            continue
        bare = re.sub(r'"[^"]*"', '""', line)
        bare = re.sub(r"-->|---|==>|-\.->|--[ox]|<--", " ", bare)
        stack: list[str] = []
        for ch in bare:
            if ch in "([{":
                stack.append(ch)
            elif ch in ")]}":
                if not stack or stack[-1] != pairs[ch]:
                    problems.append(f"line {line_no}: unbalanced {ch!r}")
                    stack = []
                    break
                stack.pop()
        else:
            if stack:
                problems.append(f"line {line_no}: unclosed {stack[-1]!r}")
        word = line.strip().split()[0] if line.strip() else ""
        if word == "subgraph":
            depth += 1
        elif line.strip() == "end":
            depth -= 1
            if depth < 0:
                problems.append(f"line {line_no}: 'end' without 'subgraph'")
                depth = 0
    if depth:
        problems.append(f"{depth} subgraph(s) without 'end'")
    return problems


def check_mermaid(root: Path, errors: list[str]) -> None:
    if (root / ECO).is_dir():
        for path in sorted((root / ECO).rglob("*.mmd")):
            for problem in lint_mermaid(path.read_text(encoding="utf-8")):
                errors.append(f"{rel(root, path)}: mermaid: {problem}")
    for path in markdown_files(root):
        text = path.read_text(encoding="utf-8")
        for m in re.finditer(r"^```mermaid\n(.*?)^```", text, re.S | re.M):
            line_no = text[:m.start()].count("\n") + 1
            for problem in lint_mermaid(m.group(1)):
                errors.append(f"{rel(root, path)}:{line_no}: mermaid: {problem}")


def check_adrs(root: Path, errors: list[str]) -> None:
    directory = root / DECISIONS
    if not directory.is_dir():
        errors.append(f"{DECISIONS.as_posix()}: missing")
        return
    files = sorted(directory.glob("ADR-2[0-9][0-9]-*.md"))
    if not files:
        errors.append(f"{DECISIONS.as_posix()}: no ADR-2nn files")
    for path in files:
        headings = set()
        for line in strip_code(path.read_text(encoding="utf-8")):
            m = HEADING_RE.match(line)
            if m and len(m.group(1)) >= 2:
                headings.add(m.group(2).strip().lower())
        missing = [h for h in ADR_HEADINGS if h.lower() not in headings]
        if missing:
            errors.append(f"{rel(root, path)}: missing headings: {', '.join(missing)}")


def check_baseline(root: Path, errors: list[str]) -> None:
    path = root / REGISTER
    if not path.is_file():
        errors.append(f"{rel(root, path)}: missing")
    else:
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            errors.append(f"{rel(root, path)}: invalid JSON: {exc}")
        else:
            entries = [e for v in data.values() if isinstance(v, list) for e in v if isinstance(e, dict) and "id" in e]
            ids = {e["id"] for e in entries}
            if len(entries) != REGISTER_ENTRIES or len(ids) != REGISTER_ENTRIES:
                errors.append(f"{rel(root, path)}: {len(entries)} entries ({len(ids)} unique), expected {REGISTER_ENTRIES}")
            total = (data.get("counts") or {}).get("total_entries")
            if total is not None and total != REGISTER_ENTRIES:
                errors.append(f"{rel(root, path)}: counts.total_entries is {total}, expected {REGISTER_ENTRIES}")
    path = root / FLOWS
    if not path.is_file():
        errors.append(f"{rel(root, path)}: missing")
    else:
        with path.open(encoding="utf-8", newline="") as handle:
            rows = [r for r in csv.reader(handle) if r]
        if len(rows) - 1 != FLOW_ROWS:
            errors.append(f"{rel(root, path)}: {len(rows) - 1} flow rows, expected {FLOW_ROWS}")


def check_links(root: Path, errors: list[str]) -> None:
    cache: dict = {}
    for path in markdown_files(root):
        for line_no, line in enumerate(strip_code(path.read_text(encoding="utf-8")), 1):
            for m in LINK_RE.finditer(line):
                target = m.group(1) or m.group(2)
                if re.match(r"^[a-z][a-z0-9+.-]*:", target, re.I):
                    continue  # http:, https:, mailto: and similar
                if target.startswith("<") and target.endswith(">"):
                    target = target[1:-1]
                file_part, _, anchor = target.partition("#")
                file_part = file_part.split("?")[0]
                dest = (path.parent / file_part).resolve() if file_part else path
                where = f"{rel(root, path)}:{line_no}"
                if not dest.exists():
                    errors.append(f"{where}: link target {target} does not exist")
                    continue
                if anchor and dest.is_file() and dest.suffix == ".md":
                    if anchor not in anchors_of(dest, cache):
                        errors.append(f"{where}: anchor #{anchor} not found in {rel(root, dest)}")


def _expand_items(text: str) -> set[str]:
    """Return the backlog item IDs in a table cell; 'EI03–EI05' expands to EI03, EI04, EI05."""
    found: set[str] = set()
    for m in ITEM_RE.finditer(text):
        first, last = m.group(1), m.group(2)
        if not last:
            found.add(first)
            continue
        a = re.fullmatch(r"(EB:B|EI)(\d{2})", first)
        b = re.fullmatch(r"(EB:B|EI)(\d{2})", last)
        if a and b and a.group(1) == b.group(1) and int(a.group(2)) <= int(b.group(2)):
            found.update(f"{a.group(1)}{n:02d}" for n in range(int(a.group(2)), int(b.group(2)) + 1))
        else:
            found.update((first, last))
    return found


def _row_gates(first_cell: str) -> set[str] | None:
    m = GATE_LABEL_RE.match(first_cell.strip())
    if not m:
        return None
    if m.group(1):
        return {"X1", "X2", "X3", "X4"}
    if m.group(3):
        return {"early-lane"}
    return {m.group(2)}


def _split_row(line: str) -> list[str]:
    body = line.strip()
    if body.startswith("|"):
        body = body[1:]
    if body.endswith("|") and not body.endswith("\\|"):
        body = body[:-1]
    return [c.strip() for c in re.split(r"(?<!\\)\|", body)]


def check_gate_table(root: Path, errors: list[str]) -> None:
    """The gate roadmap 'Integration items' column must equal the backlog gates field."""
    path, backlog = root / ARCHITECTURE, root / BACKLOG
    if not path.is_file() or not backlog.is_file():
        return  # reported elsewhere (missing backlog) or not part of this package
    try:
        data = load_yaml(backlog)
    except Exception:  # noqa: BLE001 - check_backlog reports parse errors
        return
    by_gate: dict[str, set[str]] = {}
    for item in (data or {}).get("items") or []:
        if isinstance(item, dict):
            for gate in item.get("gates") or []:
                by_gate.setdefault(str(gate), set()).add(str(item.get("id")))
    where = rel(root, path)
    lines = path.read_text(encoding="utf-8").split("\n")
    column, rows = None, []
    for line_no, line in enumerate(lines, 1):
        if not line.lstrip().startswith("|"):
            column = None
            continue
        cells = _split_row(line)
        lowered = [c.lower() for c in cells]
        if column is None and GATE_COLUMN in lowered:
            column = lowered.index(GATE_COLUMN)
            continue
        if column is None or column >= len(cells) or set("".join(cells)) <= set("-: "):
            continue
        gates = _row_gates(cells[0])
        if gates is not None:
            rows.append((line_no, cells[0], gates, _expand_items(cells[column])))
    if not rows:
        errors.append(f"{where}: no gate roadmap table with an 'Integration items' column")
        return
    covered: set[str] = set()
    for line_no, label, gates, listed in rows:
        covered |= gates
        expected = set().union(*(by_gate.get(g, set()) for g in gates))
        name = "/".join(sorted(gates))
        missing, extra = sorted(expected - listed), sorted(listed - expected)
        if missing:
            errors.append(f"{where}:{line_no}: gate row {name}: omits {', '.join(missing)} (backlog gates field names {name})")
        if extra:
            errors.append(f"{where}:{line_no}: gate row {name}: lists {', '.join(extra)} without gate {name} in the backlog")
    for gate in sorted(set(by_gate) - covered):
        errors.append(f"{where}: gate {gate} is used in the backlog but has no gate roadmap row")


def check_package(root: Path) -> list[str]:
    errors: list[str] = []
    backlog_ids, increments = check_backlog(root, errors)
    contract_ids = check_contracts(root, errors, backlog_ids)
    check_references(root, errors, backlog_ids, increments, contract_ids)
    check_diagrams(root, errors)
    check_mermaid(root, errors)
    check_adrs(root, errors)
    check_baseline(root, errors)
    check_gate_table(root, errors)
    check_links(root, errors)
    return errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Check the EoS ecosystem architecture package.")
    parser.add_argument("root", nargs="?", default=str(Path(__file__).resolve().parents[1]),
                        help="repository root that contains docs/ecosystem and decisions (default: this repository)")
    try:
        args = parser.parse_args(argv)
    except SystemExit as exc:
        return 0 if exc.code == 0 else 2
    root = Path(args.root).resolve()
    if not (root / ECO).is_dir() or not (root / DECISIONS).is_dir():
        print(f"usage error: {root} has no {ECO.as_posix()} and {DECISIONS.as_posix()} directories", file=sys.stderr)
        return 2
    errors = check_package(root)
    for error in errors:
        print(error)
    if errors:
        print(f"FAIL: {len(errors)} violation(s)")
        return 1
    print("OK: ecosystem package is consistent")
    return 0


if __name__ == "__main__":
    sys.exit(main())
