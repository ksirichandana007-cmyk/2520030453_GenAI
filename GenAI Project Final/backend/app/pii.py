import re
PATTERNS = {
    "EMAIL": r"[\w.+-]+@[\w-]+\.[\w.]+",
    "PAN": r"\b[A-Za-z]{5}\d{4}[A-Za-z]\b",
    "APPLICATION": r"\b[A-Za-z]{2,5}[-/]\d{4,}\b",
    "ID": r"(?<!\w)(?:[\dXx][ -]?){8,}[\dXx](?!\w)",
    "NUMBER": r"(?<!\d)\d{6,}(?!\d)",
}
# Personal context without a number also stays local.
KEYWORDS = ["aadhaar","aadhar","account","password","otp","pan card","my income","yearly income","salary","disease","hiv",
    "my name is","my address","bank card","mobile number","phone number","application number",
    "ఆధార్","ఖాతా","ఆదాయం","నా పేరు ","బ్యాంక్","మొబైల్","దరఖాస్తు సంఖ్య",
    "आधार","खाता","मेरी सालाना आय","मेरा नाम","बैंक","मोबाइल","आवेदन संख्या"]
def analyse(text):
    masked, found = text, []
    for name, pat in PATTERNS.items():
        masked, n = re.subn(pat, f"[{name}]", masked)
        if n: found.append(name)
    if any(k in text.lower() for k in KEYWORDS): found.append("PERSONAL_CONTEXT")
    return masked, found
