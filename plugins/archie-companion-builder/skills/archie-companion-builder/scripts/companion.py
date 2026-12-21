#!/usr/bin/env python3
"""Copy district documents word for word, then check and zip a district companion.

  python3 companion.py read ORIGINAL COPY.md
      Copies one PDF, Word or text file into markdown and prints a report.
      Adds nothing, repairs nothing. Ends with READY, ASK, SEND BACK or LEAVE OUT.

  python3 companion.py pack COMPANION-FOLDER OUT.zip [ORIGINAL COPY.md ...] [--changing OLD-FOLDER]
      Checks the finished companion, compares each copy with its original,
      prints the word count table and writes the zip. Ends with PACKED or FIX.
      With --changing, also lists what changed since the older version, and
      does not object to anything the older version already had.

  python3 companion.py compare PACKED.zip INSTALLED-FOLDER
      Compares an installed companion with the zip, file by file.
      Ends with SAME or DIFFERENT.

Standard library only for Word and text files. PDFs need one of: pypdf,
pymupdf, pdfplumber, or the pdftotext command. Two are better: the second
checks the first.
"""
import os
import re
import shutil
import subprocess
import sys
import xml.etree.ElementTree as ET
import zipfile
from collections import Counter

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
FALLBACK = "{http://schemas.openxmlformats.org/markup-compatibility/2006}Fallback"
AS_PDF = "ask for the same document saved as a PDF from Word (File, Save As, PDF), and use that"
STATEMENT = ("RI policy governs unless a lawful local rule applies. Every document in this overlay ranks below "
             "the Rotary International governing documents. When they conflict, cite both, state which governs, "
             "and flag the conflict rather than silently choosing.")
FOOTER = ("Every document in this folder ranks below the Rotary International governing documents bundled "
          "with rotary-archie. RI policy governs unless a lawful local rule applies.")
# Companions built before this skill carry this wording. It is still accepted.
OLDER_FOOTER = FOOTER.replace("below the Rotary", "below all eight Rotary")
VERIFY = "Verify current contacts with the district before relying on them."


# ---------- Word ----------

def word_text(node, out):
    """Text of a Word element in reading order. Table cells are separated by tabs."""
    for child in node:
        tag = child.tag
        if tag in (FALLBACK, W + "del", W + "moveFrom", W + "instrText"):
            continue
        if tag == W + "t":
            out.append(child.text or "")
        elif tag == W + "tab":
            out.append("\t")
        elif tag in (W + "br", W + "cr"):
            out.append("\n")
        elif tag == W + "noBreakHyphen":
            out.append("-")
        elif tag == W + "tc":
            cell = []
            word_text(child, cell)
            out.append(re.sub(r"\n+", " ", "".join(cell).strip("\n")) + "\t")
        elif tag != W + "tabs":
            word_text(child, out)
            if tag in (W + "p", W + "tr"):
                out.append("\n")


def read_word(path):
    back, note = [], []
    with zipfile.ZipFile(path) as z:
        parts = {n: ET.fromstring(z.read(n)) for n in z.namelist()
                 if re.fullmatch(r"word/(document|styles|numbering|footnotes|endnotes|comments|header\d*|footer\d*)\.xml", n)}
    body = parts["word/document.xml"]

    def has(*tags):
        return any(next(body.iter(W + t), None) is not None for t in tags)

    if has("ins", "del", "moveFrom", "moveTo"):
        back.append("The file has tracked changes, so it is not clear which wording was adopted: ask for a clean copy with every change accepted or rejected.")
    # Numbers Word generates (1., 1.1, Article I) are not stored in the text, so a copy would lose them.
    formats, levels = {}, {}
    numbering = parts.get("word/numbering.xml")
    if numbering is not None:
        for a in numbering.iter(W + "abstractNum"):
            levels[a.get(W + "abstractNumId")] = {
                lv.get(W + "ilvl"): lv.find(W + "numFmt").get(W + "val") for lv in a.iter(W + "lvl") if lv.find(W + "numFmt") is not None}
        for n in numbering.iter(W + "num"):
            formats[n.get(W + "numId")] = levels.get(n.find(W + "abstractNumId").get(W + "val"), {})

    def list_format(holder):
        found = holder.find(f"{W}pPr/{W}numPr")
        if found is None or found.find(W + "numId") is None:
            return None
        lvl = found.find(W + "ilvl")
        return formats.get(found.find(W + "numId").get(W + "val"), {}).get(lvl.get(W + "val") if lvl is not None else "0", "none")

    styles = {s.get(W + "styleId"): s for s in parts.get("word/styles.xml", ET.Element("x")).iter(W + "style")}

    def style_format(sid):
        seen = set()
        while sid in styles and sid not in seen:
            seen.add(sid)
            fmt = list_format(styles[sid])
            if fmt:
                return fmt
            base = styles[sid].find(W + "basedOn")
            sid = base.get(W + "val") if base is not None else None
        return None

    numbered = bullets = 0
    for p in body.iter(W + "p"):
        style = p.find(f"{W}pPr/{W}pStyle")
        fmt = list_format(p) or (style_format(style.get(W + "val")) if style is not None else None)
        if fmt == "bullet":
            bullets += 1
        elif fmt and fmt != "none" and any(t.text for t in p.iter(W + "t")):
            numbered += 1
    if numbered:
        back.append(f"{numbered} paragraphs use numbers that Word generates (such as 1.1 or Article II). Those numbers are not in the file's text, so the copy would lose them and could not be cited: {AS_PDF}.")
    if bullets:
        note.append(f"{bullets} bullet marks that Word draws are not in the copy; the words beside them are")
    extra = [k for k, n in (("text boxes", "txbxContent"), ("hidden text", "vanish"), ("symbol characters", "sym")) if has(n)]
    for name in ("footnotes", "endnotes"):
        if any(t.text for t in parts.get(f"word/{name}.xml", ET.Element("x")).iter(W + "t")):
            extra.append(name)
    if extra:
        back.append(f"The file has {', '.join(extra)}, which this copy would lose or misplace: {AS_PDF}.")
    if "word/comments.xml" in parts and any(t.text for t in parts["word/comments.xml"].iter(W + "t")):
        note.append("reviewer comments in the file are not in the copy")
    seen = set()
    for name, root in sorted(parts.items()):
        if re.search(r"header|footer", name):
            out = []
            word_text(root, out)
            words = " ".join("".join(out).split())
            if words and words not in seen:
                seen.add(words)
                note.append(f'page {"header" if "header" in name else "footer"} not in the copy: "{words}"')
    out = []
    word_text(body, out)
    return "".join(out), [], note, back


# ---------- PDF ----------

def pdf_pymupdf(path):
    import pymupdf
    with pymupdf.open(path) as doc:
        return [p.get_text() for p in doc], [any(i[2] >= 1000 for i in p.get_images()) for p in doc]


def pdf_pypdf(path):
    import pypdf
    reader = pypdf.PdfReader(path)

    def big_image(page):
        try:
            found = (page["/Resources"].get("/XObject") or {})
            return any(x.get_object().get("/Subtype") == "/Image" and x.get_object().get("/Width", 0) >= 1000
                       for x in found.get_object().values())
        except Exception:
            return False
    return [p.extract_text() or "" for p in reader.pages], [big_image(p) for p in reader.pages]


def pdf_pdfplumber(path):
    import pdfplumber
    with pdfplumber.open(path) as doc:
        return ([p.extract_text() or "" for p in doc.pages],
                [any(i["srcsize"][0] >= 1000 for i in p.images) for p in doc.pages])


def pdf_pdftotext(path):
    # -layout keeps hyphens at line ends, which other output drops, but it mixes columns.
    # -raw follows the order the PDF stores, so a different order means columns.
    if not shutil.which("pdftotext"):
        raise ImportError("pdftotext")
    text = subprocess.run(["pdftotext", "-layout", "-enc", "UTF-8", path, "-"], check=True, capture_output=True).stdout.decode("utf-8")
    pages = text.split("\f")[:-1]
    raw = subprocess.run(["pdftotext", "-raw", "-enc", "UTF-8", path, "-"], check=True, capture_output=True).stdout.decode("utf-8")
    if re.sub(r"[\s-]", "", raw) != re.sub(r"[\s-]", "", text):
        raise ValueError("this reader cannot tell the order of the text, which usually means columns or tables; install pypdf or pymupdf")
    return pages, [False] * len(pages)


READERS = (("pypdf", pdf_pypdf), ("pymupdf", pdf_pymupdf), ("pdfplumber", pdf_pdfplumber), ("pdftotext", pdf_pdftotext))


def plain(text):
    return re.sub("[\u200b\u200c\u200d\u2060\ufeff\u00ad]", "", text).split()


def pages_list(numbers):
    return ", ".join(map(str, numbers))


def read_pdf(path):
    ask, note, results, problems = [], [], [], []
    for name, reader in READERS:
        if len(results) == 2:
            break
        try:
            results.append((name, *reader(path)))
        except ImportError:
            continue
        except Exception as error:
            problems.append(f"{name}: {error}")
    if not results:
        print("STOP: PDFs cannot be read here" + (f" ({'; '.join(problems)})." if problems else ", because no PDF reader is installed."))
        print("Word and text files still work. In this order:\n"
              "1. Try: python3 -m pip install pypdf   then run this again.\n"
              "2. If that fails, ask the person for the same document as a Word file (.docx).\n"
              "3. If there is none, leave the document out and record it as open. Do not copy it by looking at the pages.")
        sys.exit(4)
    name, pages, scans = results[0]
    empty = [i + 1 for i, p in enumerate(pages) if not p.split()]
    if len(empty) == len(pages):
        return None, ask, note, []
    if empty:
        ask.append(f"No text on page {pages_list(empty)} of {len(pages)}. Look at each one: a blank page is fine, a scanned page means the copy is incomplete. Ask for a version with selectable text, or leave the document out.")
    pictured = [i + 1 for i, (p, s) in enumerate(zip(pages, scans)) if s and p.split()]
    if len(pictured) == len(pages) - len(empty):
        ask.append("Every page is a large picture with text behind it, so this looks like a scan that software has already read. Such text often has wrong words. Compare a page with the picture, and ask whether there is an original file.")
    text = "\n\n".join(p.strip("\n") for p in pages)
    marks = len(re.findall("(?m)^\\s*[\ue000-\uf8ff](?=\\s)", text))
    if marks:
        note.append(f"{marks} bullet marks came through as unreadable symbols; the words beside them are unaffected")
    damaged = -marks + len(re.findall("[\ufffd\ue000-\uf8ff]|\\(cid:\\d+\\)", text))
    if damaged:
        ask.append(f"{damaged} characters came through damaged. Find them in the copy, show the person, and ask for a Word copy or a fresh PDF.")
    if len(results) == 2:
        other = results[1]
        a, b = Counter(plain(text)), Counter(plain(" ".join(other[1])))
        only_a, only_b = list((a - b).elements()), list((b - a).elements())
        note.append(f"read with {name}, checked with {other[0]}: {sum(a.values())} and {sum(b.values())} words")
        if sorted("".join(only_a)) == sorted("".join(only_b)):
            if only_a:
                note.append(f"the two readers put spaces in different places: {only_a[:15]} and {only_b[:15]}")
        else:
            ask.append(f"The two readers disagree. Only in the copy: {only_a[:15]}. Only in the second reading: {only_b[:15]}. Look at those places in the original before accepting the copy.")
    else:
        note.append(f"read with {name}; no second reader here to check it")
    return text, ask, note, []


# ---------- commands ----------

def read_original(path):
    ext = os.path.splitext(path)[1].lower()
    if ext == ".pdf":
        return read_pdf(path)
    if ext == ".docx":
        return read_word(path)
    if ext in (".txt", ".md"):
        with open(path, encoding="utf-8-sig") as fh:
            return fh.read(), [], [], []
    sys.exit(f"STOP: {ext or 'this kind of file'} cannot be read here. Ask for a PDF or a .docx copy.")


def finish(text):
    return text.strip("\n") + "\n"


def command_read(original, copy):
    text, ask, note, back = read_original(original)
    print(f"Original: {os.path.basename(original)}")
    if text is None or not text.split():
        print("LEAVE OUT: no readable text on any page. It is a scan or a picture. Nothing was written.")
        return 2
    if back:
        for line in back:
            print(f"Problem: {line}")
        print("SEND BACK: nothing was written. If the person cannot supply a better file, leave this one out and record it as open.")
        return 5
    with open(copy, "w", encoding="utf-8") as fh:
        fh.write(finish(text))
    print(f"Copy: {os.path.basename(copy)}, {len(text.split())} words, cleanup: none")
    for line in note:
        print(f"Note for MANIFEST.md: {line}")
    for line in ask:
        print(f"Ask: {line}")
    print("ASK: settle the points above with the person before using this copy." if ask else "READY")
    return 3 if ask else 0


def load(path):
    if not os.path.isfile(path):
        return ""
    with open(path, encoding="utf-8") as fh:
        return fh.read()


def list_files(folder):
    found = []
    for root, dirs, names in os.walk(folder):
        dirs[:] = [d for d in dirs if not d.startswith((".", "__"))]
        found += [os.path.relpath(os.path.join(root, n), folder) for n in names if not n.startswith(".")]
    return sorted(found)


def check(folder):
    """What is wrong with a companion, and what a person should look at."""
    name, fix, look = os.path.basename(folder), [], []
    number = name[len("rotary-d"):]
    if not re.fullmatch(r"rotary-d\d{4}", name):
        fix.append(f"the folder must be named rotary-dXXXX, not {name}")
    base = os.path.join(folder, "knowledge-base", f"district-{number}")

    paths = [os.path.join(folder, "SKILL.md"), os.path.join(base, "MANIFEST.md"),
             os.path.join(base, f"d{number}-05-district-profile.md")]
    fix += [f"missing {os.path.relpath(p, folder)}" for p in paths if not os.path.isfile(p)]
    skill, manifest, profile = map(load, paths)
    head = re.match(r"---\n(.*?)\n---\n", skill, re.S)
    fields = dict(re.findall(r"^(name|description):[ \t]*(.+)$", head.group(1), re.M)) if head else {}
    description = fields.get("description", "").strip().strip("\"'")
    if fields.get("name", "").strip() != name:
        fix.append(f"SKILL.md must open with a header whose name is {name}")
    if not 0 < len(description) <= 500 or re.search(r"[<>]", description) or description in (">", "|"):
        fix.append("the description must be on one line, 1 to 500 characters, with no angle brackets")
    flat = " ".join(re.sub(r"^\s*>\s?", "", skill, flags=re.M).split())
    if STATEMENT not in flat:
        fix.append("SKILL.md point 4 must carry the ranking statement word for word")
    if "In the district's own words:" not in skill.replace("\u2019", "'"):
        fix.append("SKILL.md needs the line \"In the district's own words:\"")
    if not re.search(rf"{name} version \d+\.\d+\.\d+, built \d{{4}}-\d\d-\d\d, generated with AI assistance\.", skill):
        fix.append("SKILL.md point 10 needs the version line with a real date")
    if VERIFY not in manifest:
        fix.append(f'MANIFEST.md needs the line "{VERIFY}"')
    if manifest.strip().splitlines()[-1:] not in ([FOOTER], [OLDER_FOOTER]):
        fix.append("the last line of MANIFEST.md must be the fixed ranking line, word for word")
    if profile and not re.match(r"District profile: from .+Not an adopted district document\.", profile):
        fix.append("the district profile must open with its fixed first line")

    for short in list_files(folder):
        path = os.path.join(folder, short)
        if not path.endswith((".md", "agents/openai.yaml", "assets/icon.svg")):  # ChatGPT adds the last two itself
            fix.append(f"{short} is not text; a companion holds markdown files only")
        if os.path.dirname(path) == base and os.path.basename(path) != "MANIFEST.md":
            if not re.fullmatch(rf"d{number}-0[1-5]-[a-z0-9-]+\.md", os.path.basename(path)):
                fix.append(f"{short} does not follow the name pattern d{number}-NN-short-name.md")
            if os.path.basename(path) not in manifest:
                fix.append(f"{short} has no row in MANIFEST.md")
    for listed in set(re.findall(rf"d{number}-0[1-5]-[a-z0-9-]+\.md", manifest + skill)):
        if not os.path.isfile(os.path.join(base, listed)):
            fix.append(f"{listed} is listed but is not in the companion")
    for label, text in (("SKILL.md", skill), ("MANIFEST.md", manifest), ("the district profile", profile)):
        for hit in sorted(set(re.findall(r"[\w.+-]+@[\w.-]+\w|\(?\b\d{3}\)?[ .-]\d{3}[ .-]\d{4}\b", text))):
            look.append(f"{label} prints {hit}. Keep it only if it is a shared district address, or the person asked for it.")
    return fix, look


def command_pack(folder, out, pairs, old=None):
    folder = os.path.abspath(folder)
    fix, look = check(folder)
    files = list_files(folder)
    checked = {os.path.abspath(c) for c in pairs[1::2]}
    if old:
        old = os.path.abspath(old)
        before = check(old)[0]
        look += [f"The older version already had this, so it is not a fault in the change: {line}" for line in fix if line in before]
        fix = [line for line in fix if line not in before]
        was = set(list_files(old))
        print("Changed since the older version:")
        if was == set(files) and all(load(os.path.join(old, f)) == load(os.path.join(folder, f)) for f in files):
            print("- nothing")
        for short in sorted(was | set(files)):
            if short not in was:
                print(f"- added {short}")
            elif short not in files:
                print(f"- removed {short}")
            elif load(os.path.join(old, short)) != load(os.path.join(folder, short)):
                print(f"- changed {short}")
                if re.search(r"-0[1-4]-", short) and os.path.join(folder, short) not in checked:
                    fix.append(f"{short} changed, but no original was given to compare it with")

    print("| Original | Words | File in the companion | Words | Result |\n|---|---|---|---|---|")
    for original, copy in zip(pairs[::2], pairs[1::2]):
        text, (source, _, _, back) = load(copy), read_original(original)
        source = finish(source or "")
        if back:
            fix.append(f"{os.path.basename(original)} was sent back, so it cannot go in: {' '.join(back)}")
        same = source == text
        print(f"| {os.path.basename(original)} | {len(source.split())} | {os.path.basename(copy)} | {len(text.split())} | {'identical' if same else 'DIFFERENT'} |")
        if not same:
            fix.append(f"{os.path.basename(copy)} is not the same as its original; run read again and leave the copy alone")
    for short in files:
        path = os.path.join(folder, short)
        if re.search(r"-0[1-4]-", os.path.basename(path)) and path not in checked:
            print(f"| not given | | {os.path.basename(path)} | {len(load(path).split())} | not compared this time |")
    for line in look:
        print(f"Look: {line}")
    if fix:
        print("\n".join(f"Fix: {line}" for line in fix) + "\nFIX: nothing was zipped.")
        return 1
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for short in files:
            z.write(os.path.join(folder, short), short)
    print(f"PACKED: {out}")
    return 0


def command_compare(packed, installed):
    bad = 0
    with zipfile.ZipFile(packed) as z:
        for name in sorted(z.namelist()):
            path = os.path.join(installed, name)
            if not os.path.isfile(path):
                result = "missing"
            else:
                with open(path, "rb") as fh:
                    result = "same" if fh.read() == z.read(name) else "different"
            bad += result != "same"
            print(f"{result}: {name}")
        extra = sorted(set(list_files(installed)) - set(z.namelist()))
    for name in extra:
        print(f"added by the assistant: {name}")
    print("DIFFERENT: tell the person which files, and do not call the install finished." if bad else "SAME")
    return 1 if bad else 0


if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) == 3 and a[0] == "read":
        sys.exit(command_read(a[1], a[2]))
    if len(a) == 3 and a[0] == "compare":
        sys.exit(command_compare(a[1], a[2]))
    old = None
    if "--changing" in a[:-1]:
        i = a.index("--changing")
        old = a[i + 1]
        del a[i:i + 2]
    if len(a) >= 3 and a[0] == "pack" and len(a) % 2:
        sys.exit(command_pack(a[1], a[2], a[3:], old))
    sys.exit(__doc__)
