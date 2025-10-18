import datetime

def generate_report(original, reconstructed, links):
    """Create a nicely formatted Reconstruction Report string."""
    lines = []
    lines.append("--- RECONSTRUCTION REPORT ---")
    lines.append(f"[Timestamp] {datetime.datetime.now().isoformat()}")
    lines.append("\n[Original Fragment]\n> " + original)
    lines.append("\n[AI-Reconstructed Text]\n> " + reconstructed)
    lines.append("\n[Contextual Sources]")
    for i, link in enumerate(links, start=1):
        lines.append(f"{i}. {link['title']} — {link['link']}")
    return "\n".join(lines)

def save_report(text, filename="report.txt"):
    with open(filename, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"\n✅ Report saved to {filename}")
