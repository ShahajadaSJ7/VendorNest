import logging

log = logging.getLogger("vendornest.later")


def later(feature: str, detail: str) -> dict:
    """Labelled stub for work that is outside the MVP."""
    log.info("LATER stub %s — %s", feature, detail)
    return {"status": "later", "feature": feature, "detail": detail}
