from .pii import analyse
URGENT = ["urgent","emergency","immediately","today","tomorrow","deadline","stolen","burst","since morning","help.",
    "అత్యవసర","ఈరోజ","రేపటి","వెంటనే","ఉదయం నుండి","పగిలింది",
    "तुरंत","आपातकाल","आज ","कल तक","सुबह से","फट गया"]
def language(text):
    if any("\u0c00" <= c <= "\u0c7f" for c in text): return "Telugu"
    if any("\u0900" <= c <= "\u097f" for c in text): return "Hindi"
    return "English"
def route(text, private=False):
    """Privacy first, urgency second, cost third."""
    masked, pii = analyse(text)
    urgent = any(k in text.lower() for k in URGENT)
    if pii or private: tier, reason = "local", "Personal data or private mode"
    elif urgent: tier, reason = "fast", "Urgent query"
    else: tier, reason = "economy", "Normal query"
    return {"tier": tier, "reason": reason, "masked": masked, "pii": pii, "urgent": urgent, "language": language(text)}
