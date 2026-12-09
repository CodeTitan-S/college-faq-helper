from pathlib import Path


def read_faq(path):
    """Turn the FAQ file into a list of sections."""
    sections = []
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        if line.startswith("## "):
            sections.append({"title": line[3:], "text": ""})
        elif sections and line.strip():
            old = sections[-1]["text"]
            sections[-1]["text"] = (old + " " + line).strip()
    return sections


def find_by_title(sections, keyword):
    """Return sections whose title contains the keyword (case-insensitive)."""
    matches = []
    keyword = keyword.lower()
    for section in sections:
        if keyword in section["title"].lower():
            matches.append(section)
    return matches


sections = read_faq("data/faq.md")
print(f"Loaded {len(sections)} FAQ sections:")
for number, section in enumerate(sections, start=1):
    print(number, section["title"])

print()
print("First answer:", sections[0]["text"])

print()
print("Sections matching 'library':")
for match in find_by_title(sections, "library"):
    print("-", match["title"], "->", match["text"])
