import re

NUM = r'(\d+(?:\.\d+)?)'
MULT = {'lakh':100000,'lakhs':100000,'lac':100000,'lacs':100000,'thousand':1000,'hazaar':1000,'k':1000}

def get_quantity(text):
    t = re.sub(r'(?<=\d),(?=\d)', '', text.lower())
    # drop phone numbers, sizes and specs before looking for a quantity
    t = re.sub(r'\b\d{10,}\b', ' ', t)
    t = re.sub(NUM + r'(\s*[x*×]\s*' + NUM + r')+', ' ', t)
    t = re.sub(NUM + r'\s*(gsm|microns?|mic|inch|cm|mm|ply)\b', ' ', t)
    m = re.search(NUM + r'\s*(lakhs?|lacs?|thousand|hazaar|k)\b', t)
    if m:
        q = float(m[1]) * MULT[m[2]]
    else:
        m = (re.search(NUM + r'\s*(?:pcs|pieces|bags|boxes|cartons|pouches|mt|tonnes?|tons?)\b', t)
             or re.search(NUM + r'(?![\d.])(?!\s*kg)', t)
             or re.search(NUM, t))
        if not m:
            return None
        q = float(m[1])
    return int(q) if q.is_integer() else q

def parse_rfq(text: str) -> dict:
    text_lower = text.lower()
    
    category = "woven_sack"
    if "pouch" in text_lower:
        category = "pouch"
    elif any(k in text_lower for k in ["bopp", "bop"]):
        category = "bopp_bag"
    elif any(k in text_lower for k in ["fibc", "jumbo", "bulk"]):
        category = "fibc"
    elif any(k in text_lower for k in ["carton", "mono"]):
        category = "mono_carton"
    elif any(k in text_lower for k in ["box", "corrugated"]):
        category = "corrugated_box"
    elif any(k in text_lower for k in ["shrink", "stretch", "film", "ldpe", "sheet"]):
        category = "film"
    elif any(k in text_lower for k in ["woven", "sack", "cement", "ad star", "bag"]):
        category = "woven_sack"

    quantity = get_quantity(text)

    unit = None
    if quantity is not None:
        if re.search(r'\d\s*(?:lakhs?|lacs?|hazaar|thousand|k)?\s*(?:pcs|pieces)\b', text_lower):
            unit = "pcs"
        elif re.search(r'\b(kg|kgs|kilogram)\b', text_lower):
            unit = "kg"
        elif re.search(r'\b(mt|ton|tons|tonne|tonnes)\b', text_lower):
            unit = "mt"
        else:
            unit = "pcs"

    gsm = None
    gsm_match = re.search(r'(\d+)\s*gsm', text_lower)
    if gsm_match:
        gsm = int(gsm_match.group(1))

    micron = None
    mic_match = re.search(r'(\d+)\s*(?:mic|micron|microns)', text_lower)
    if mic_match:
        micron = int(mic_match.group(1))

    location = None
    cities = ["nashik", "patna", "lucknow", "ludhiana", "raipur", "mumbai", "jaipur", "delhi", "surat", "gwalior", "pune", "indore", "bhopal", "nagpur", "vadodara", "chennai"]
    for city in cities:
        if city in text_lower:
            location = city.capitalize()
            break

    return {
        "category": category,
        "quantity": quantity,
        "unit": unit,
        "gsm": gsm,
        "micron": micron,
        "location": location
    }
