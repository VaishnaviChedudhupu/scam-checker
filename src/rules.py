import re

RULES = [
    {
        "name": "asks_for_money",
        "weight": 40,
        "message": "Asks for money (fee, deposit or payment) before the job or internship",
        "pattern": r"\b(registration|profile\s*creation|processing|training|security|refundable|joining|onboarding|interview|certification|kit)\s*(fee|fees|charges?|deposit|amount)\b"
                   r"|\b(pay|paying|payment|deposit|transfer)\b.{0,40}\b(profile|registration|training|internship|placement|joining)\b"
                   r"|\b(pay|deposit|transfer)\b.{0,30}(₹|rs\.?|inr)\s?\d",
    },
    {
        "name": "guaranteed_job",
        "weight": 20,
        "message": "Promises a guaranteed job, placement or salary",
        "pattern": r"\b(100%\s*(placement|job)|guaranteed\s*(job|placement|salary)|placement\s*guarantee)\b",
    },
    {
        "name": "no_interview",
        "weight": 15,
        "message": "Offers selection or joining without a proper interview",
        "pattern": r"\b(no interview|direct selection|direct joining|without interview)\b",
    },
    {
        "name": "whatsapp_telegram",
        "weight": 15,
        "message": "Uses WhatsApp or Telegram as the contact or process channel",
        "pattern": r"\b(whatsapp|telegram)\b",
    },
    {
        "name": "urgency",
        "weight": 10,
        "message": "Uses urgency or pressure language",
        "pattern": r"\b(limited seats?|immediate joining|urgent(ly)?|apply today|hurry|last chance|only few)\b",
    },
    {
        "name": "free_email",
        "weight": 10,
        "message": "Recruiter uses a free email address (Gmail, Yahoo, etc.)",
        "pattern": r"[\w.+-]+@(gmail|yahoo|outlook|hotmail|rediffmail)\.com",
    },
]

for rule in RULES:
    rule["regex"] = re.compile(rule["pattern"], re.IGNORECASE | re.DOTALL)


def check_rules(text):
    """Return a rule score (0-100) and the list of red flags found."""
    flags = []
    score = 0
    for rule in RULES:
        if rule["regex"].search(text):
            flags.append({"name": rule["name"], "message": rule["message"]})
            score += rule["weight"]
    return {"score": min(score, 100), "flags": flags}


if __name__ == "__main__":
    scam = ("Congratulations! You are selected. Pay Rs 5000 for profile creation "
            "as an intern. Contact us on WhatsApp. Apply today, limited seats! "
            "Email hr.jobs@gmail.com")
    genuine = ("Graduate Trainee - AI & ML. Bangalore. Python and machine learning "
               "skills required. Apply through the official careers portal.")

    for label, text in [("SCAM SAMPLE", scam), ("GENUINE SAMPLE", genuine)]:
        result = check_rules(text)
        print(label, "-> score:", result["score"])
        for f in result["flags"]:
            print("  -", f["message"])