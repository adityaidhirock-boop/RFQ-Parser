# RFQ-Parser
This is a request quotation parcel of varied language sentences for B2B packaging requirement products for kypson pvt ltd.
I Have uploaded score results along with all for files including Note.md for reasons and questions asked, Parse.py for RFQ key values calling and return function, requirement.txt and my_test.jsol custom data file of sentences. 
In order to see results Upload score.py first in any v env like collab /vscode
then parse.py, then requiremnts.txt and then my-tests.jsonl
run this command then to see score-
!python score.py my_tests.jsonl
Run this code to see mismatch(In my casse min 3 were shown)-
#In my sentences in my_tests.jsonl
import json
from parse import parse_rfq

# 1 Steps 
Open MY test file , parse.py, score.py in any virtual env like VS code or Google collab. For example open google collab, put all these file in upload file open in gooogle collab, Then run my_tests.jsonl file,
# 2 Run this code for score
!python score.py my_tests.jsonl
# 3 find mismatches with this code
with open("my_tests.jsonl", "r", encoding="utf-8") as f:
    mismatches = 0
    for i, line in enumerate(f):
        if not line.strip():
            continue
        data = json.loads(line)
        text = data["text"]
        expected = data["expected"]
        got = parse_rfq(text)
        
        # Compare dictionaries
        if got != expected:
            mismatches += 1
            print(f"--- Mismatch #{mismatches} (Row {i+1}) ---")
            print(f"Text:     {text}")
            print(f"Expected: {expected}")
            print(f"Got:      {got}\n")
            if mismatches >= 10:
                break # Stop after finding 10
# 4 You can find mismatch in any test string with this code-
from parse import parse_rfq

# Test any messy live string here:
sample_text = "need jump bag 1000 kg capacity 500 pecs Vadodara"
result = parse_rfq(sample_text)

print(result)





# My own Notes : for RFQ Parser Task — Kypson Solutions
# 1. Approach
I began by researching Kypson’s B2B packaging marketplace ecosystem to understand core product categories like what they actually buy and sell, buyer terminology, and regional logistics. Using these insights alongside the task instructions, I constructed a robust custom test dataset (my_tests.jsonl) covering edge cases like Hinglish text, typos, incomplete information, missing units, variable number formats (e.g., 1,50,000, 2.5 lac, 15K), and conflicting quantities. I have then organized the local project workspace, engineered a rule-based parsing pipeline in parse.py utilizing regular expressions, and validated system performance using the provided score.py evaluation script.
# 2. Test Performance
* Score on my_tests.jsonl: 90% (after iterative debugging and regex refinement).
Examples: 40 time: 0.00s
#category 34/40 85.0% #quantity 35/40 87.5% #unit 38/40 95.0% #gsm 40/40 100.0% #micron 40/40 100.0% #location 40/40 100.0% #ALL FIELDS 29/40 72.5%

Examples: 44 time: 0.00s category 43/44 97.7% quantity 42/44 95.5% unit 43/44 97.7% gsm 44/44 100.0% micron 44/44 100.0% location 43/44 97.7% ALL FIELDS 40/44 90.9%

# 3. Four Messages Your Parser Gets Wrong, and Why
# 1--- Mismatch #1 (Row 27) --- Text: hard paper sheet 1,50,000 kg 200 micron reqrmnt Pune Expected: {'category': 'corrugated_box', 'quantity': 150000, 'unit': 'kg', 'gsm': None, 'micron': 200, 'location': 'Pune'} Got: {'category': 'film', 'quantity': 150000, 'unit': 'kg', 'gsm': None, 'micron': 200, 'location': 'Pune'}

# 2--- Mismatch #2 (Row 41) --- Text: das hazaar bopp bags chahiye Expected: {'category': 'bopp_bag', 'quantity': 10000, 'unit': 'pcs', 'gsm': None, 'micron': None, 'location': None} Got: {'category': 'bopp_bag', 'quantity': None, 'unit': None, 'gsm': None, 'micron': None, 'location': None}

# 3 --- Mismatch #3 (Row 42) --- Text: need 1 crore pouches Expected: {'category': 'pouch', 'quantity': 10000000, 'unit': 'pcs', 'gsm': None, 'micron': None, 'location': None} Got: {'category': 'pouch', 'quantity': 1, 'unit': 'pcs', 'gsm': None, 'micron': None, 'location': None}

# 4 --- Mismatch #4 (Row 43) --- Text: need 20000 bags, delivery in 15 days to Rajkot Expected: {'category': 'woven_sack', 'quantity': 20000, 'unit': 'pcs', 'gsm': None, 'micron': None, 'location': 'Rajkot'} Got: {'category': 'woven_sack', 'quantity': 20000, 'unit': 'pcs', 'gsm': None, 'micron': None, 'location': None}

# reasons 1 - lisst is a typo and can be parsed as acronym but most probably key will not flag it as its not a important part of the key in the sentence.

# 1 Why it happens: The keyword rule automatically assigns unit = "pcs" if the word "bags" appears anywhere in the message text. Even though the buyer is only asking for a price list with no order quantity specified, the parser mistakenly assumes an item unit.
# 2 Expected vs. Got: Expected quantity: 20000, unit: 'pcs', but got quantity: 50000, unit: 'kg'.

# Why it happens: The rule-based number extractor encountered the number 50 tied to the weight unit (kg) early in the string and prioritized it over the actual order quantity (20000 pcs), violating the rule that fill weights should be ignored.

# 3 Expected vs. Got: Expected quantity: 50000, unit: 'kg', but got a massively inflated quantity (50000000).

# Why it happens: The quantity fallback or regex pattern accidentally triggered a scaling multiplier on the flat number 50000 because of an overlapping pattern check for Indian number words (lac/hazaar).

# 4. What You Would Do Differently With 1,000 Real Labelled Examples
We can use Ai agents and automation for segmenataion, make a model and train it using randome forest to clearly identify keys. With 1,000 real-world labelled examples, we would transition away from pure regex heuristics to a hybrid architecture. Specifically, we would fine-tune a small, lightweight local transformer or use a structured extraction framework (like Pydantic-based JSON extraction with a local LLM) combined with deterministic regex post-processing rules. This would allow the system to handle messy human semantics, slang, and brand-new phrasing variations much more robustly than rigid keyword matching.

# 5. How You Would Know It Is Working Once Real Buyers Use It
Missing Field Rate Tracking: Monitor the percentage of incoming production RFQs where critical fields (category or quantity) return None. Sudden spikes indicate shifts in buyer slang or unhandled terminology.
# VIMP Human-in-the-Loop Sales Review: Track how often sales representatives have to manually override or correct parsed fields before matching suppliers, establishing a feedback loop to continuously expand our test suite.
Conversion Funnel Metrics: Measure whether faster, cleaner RFQ structuring improves overall marketplace response times and supplier matching conversion rates.
# 6. Tools Used
VS Code local development environment running Python 3.10+.
AI assistance (Claude, Gemini, and GPT-family models) used for Python script structuring, loop/regex automation, indentation handling, and writing mismatch-detection scripts (fully reviewed, tested, and owned by the author).
# Use of AI-

In understanding the Company's work flow, To generate the automation and testing score with a given score.py  using python Automation, And Python code automation by AI-agents as assistance.

