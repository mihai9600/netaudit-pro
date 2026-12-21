def summarize_config(text: str) -> dict:
    """Initial file statistics only. Not an SR OS syntax parser."""
    lines = text.splitlines()
    return {"line_count": len(lines), "nonempty_lines": sum(bool(line.strip()) for line in lines)}
