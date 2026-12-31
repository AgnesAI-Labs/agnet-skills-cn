"""Read basic XLSX cell values using Python's standard library.

Formatting, charts and formula recalculation are not supported. Formula cells use
cached values when available and otherwise show the formula.
"""
import posixpath
import re
import zipfile
from xml.etree import ElementTree as ET

MAIN = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"
OFFICE_REL = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
PACKAGE_REL = "http://schemas.openxmlformats.org/package/2006/relationships"


def _tag(name):
    return "{" + MAIN + "}" + name


def _part(base, target):
    return target.lstrip("/") if target.startswith("/") else posixpath.normpath(posixpath.join(base, target))


def _text(element):
    if element is None:
        return ""
    return "".join(node.text or "" for node in element.iter(_tag("t")))


def _column(ref):
    match = re.fullmatch(r"([A-Z]+)[1-9][0-9]*", ref)
    if not match:
        raise ValueError("Invalid cell reference: " + ref)
    value = 0
    for char in match.group(1):
        value = value * 26 + ord(char) - ord("A") + 1
    return value


def _letters(n):
    result = ""
    while n:
        n, rem = divmod(n - 1, 26)
        result = chr(65 + rem) + result
    return result


def _escape(value):
    return str(value).replace("\\", "\\\\").replace("|", "\\|").replace("\r\n", "\n").replace("\r", "\n").replace("\n", "<br>")


def convert_xlsx(path):
    """Return Markdown for all worksheets. Raise on malformed or oversized data."""
    with zipfile.ZipFile(path) as book:
        workbook = ET.fromstring(book.read("xl/workbook.xml"))
        relationships = ET.fromstring(book.read("xl/_rels/workbook.xml.rels"))
        rels = {
            rel.get("Id"): (rel.get("Type", ""), _part("xl", rel.get("Target", "")))
            for rel in relationships.findall("{" + PACKAGE_REL + "}Relationship")
            if rel.get("TargetMode") != "External"
        }
        strings = []
        for kind, target in rels.values():
            if kind.endswith("/sharedStrings"):
                strings = [_text(si) for si in ET.fromstring(book.read(target)).findall(_tag("si"))]
                break
        sections = []
        for sheet in workbook.iter(_tag("sheet")):
            name = sheet.get("name", "Sheet")
            rid = sheet.get("{" + OFFICE_REL + "}id")
            if rid not in rels:
                raise ValueError("Missing worksheet relationship: " + name)
            kind, target = rels[rid]
            if not kind.endswith("/worksheet"):
                continue
            worksheet = ET.fromstring(book.read(target))
            rows = []
            width = 0
            for row in worksheet.iter(_tag("row")):
                cells = {}
                for cell in row.findall(_tag("c")):
                    col = _column(cell.get("r", ""))
                    if col > 2048:
                        raise ValueError("Worksheet exceeds fallback column limit: " + name)
                    typ = cell.get("t", "")
                    v = cell.find(_tag("v"))
                    value = v.text or "" if v is not None else ""
                    if typ == "s" and value:
                        index = int(value)
                        if index < 0 or index >= len(strings):
                            raise ValueError("Invalid shared string index")
                        value = strings[index]
                    elif typ == "inlineStr":
                        value = _text(cell.find(_tag("is")))
                    elif typ == "b" and value:
                        value = "TRUE" if value == "1" else "FALSE"
                    elif not value:
                        formula = cell.find(_tag("f"))
                        if formula is not None and formula.text:
                            value = "=" + formula.text
                    if value != "":
                        cells[col] = value
                        width = max(width, col)
                if cells:
                    rows.append((row.get("r", ""), cells))
            if width * len(rows) > 2_000_000:
                raise ValueError("Worksheet exceeds fallback table size limit: " + name)
            lines = ["## " + name, ""]
            if not rows:
                lines.append("(Empty worksheet)")
            else:
                headings = ["Row"] + [_letters(n) for n in range(1, width + 1)]
                lines.append("| " + " | ".join(headings) + " |")
                lines.append("| " + " | ".join(["---"] * len(headings)) + " |")
                for number, cells in rows:
                    values = [number] + [cells.get(n, "") for n in range(1, width + 1)]
                    lines.append("| " + " | ".join(_escape(v) for v in values) + " |")
            sections.append("\n".join(lines))
        if not sections:
            raise ValueError("No worksheets found")
        return "\n\n".join(sections) + "\n"
