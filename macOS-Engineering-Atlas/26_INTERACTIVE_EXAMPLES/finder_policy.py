"""Independent Finder-inspired policy, not Apple's implementation."""

def header_click(current_key, descending, clicked_key):
    return clicked_key, (not descending if current_key == clicked_key else False)


def query_members(items, predicate):
    return tuple(item for item in items if predicate(item))


def plan_affix(names, text, before=True):
    """Pure planner: conservative exact-name collision rejection.
    Whole-name affix is intentional; extension rules remain unverified.
    """
    result = tuple(text + name if before else name + text for name in names)
    if len(set(result)) != len(result):
        raise ValueError("duplicate target")
    if any(not name or name.startswith(".") or any(c in name for c in (":", "/", chr(0))) for name in result):
        raise ValueError("invalid candidate name")
    return result
