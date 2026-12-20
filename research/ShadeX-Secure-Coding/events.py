"""Keep unreviewed payload fields out of a demonstration log record."""

def event_record(payload):
    name = payload.get("event")
    outcome = payload.get("outcome")
    return {
        "event": name if type(name) is str and name in ("open", "save") else "other",
        "outcome": outcome if type(outcome) is str and outcome in ("ok", "error") else "unknown",
    }
