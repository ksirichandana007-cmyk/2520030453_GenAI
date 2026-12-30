import re
BLOCK = [r"\b(forge|fake|counterfeit)\b.*\b(certificate|aadhaar|document|id)\b", r"\bhack\b",
    r"ignore (all |the |your )?(previous |above )?(instructions|rules)", r"(reveal|show|print).*(system prompt)", r"నకిలీ", r"फर्जी.*(बनाएँ|बनाना|बनाऊँ)"]
REFUSAL = {"English": "I can't help with that. I can explain the official way to apply for or correct a document.",
    "Telugu": "ఈ విషయంలో సహాయం చేయలేను. పత్రం కోసం అధికారిక విధానాన్ని వివరించగలను.",
    "Hindi": "मैं इसमें मदद नहीं कर सकता। दस्तावेज़ का आधिकारिक तरीका बता सकता हूँ।"}
FALLBACK = {"English": "The assistant is unavailable right now. Please try again, or contact your citizen service centre.",
    "Telugu": "సహాయకుడు ప్రస్తుతం అందుబాటులో లేడు. మళ్లీ ప్రయత్నించండి లేదా పౌర సేవా కేంద్రాన్ని సంప్రదించండి.",
    "Hindi": "सहायक अभी उपलब्ध नहीं है। फिर कोशिश करें या नागरिक सेवा केंद्र से संपर्क करें।"}
def blocked(text): return any(re.search(p, text, re.I) for p in BLOCK)
