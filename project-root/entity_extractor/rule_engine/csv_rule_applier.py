def apply_csv_rules(text, rules):
    text = text.lower()
    extracted = {}

    for category, keywords in rules.items():
        for kw in keywords:
            if kw in text:
                extracted.setdefault(category, []).append(kw)

    return extracted
