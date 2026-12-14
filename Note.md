# RFQ Parser: Note

# Approach
I began by researching Kypson’s B2B packaging marketplace ecosystem to understand core product categories like what they actually buy and sell, buyer terminology, and regional logistics. Using these insights alongside the task instructions, I constructed a robust custom test dataset (my_tests.jsonl) covering edge cases like Hinglish text, typos, incomplete information, missing units, variable number formats (e.g., 1,50,000, 2.5 lac, 15K), and conflicting quantities. I have then organized the local project workspace, engineered a rule-based parsing pipeline in parse.py utilizing regular expressions, and validated system performance using the provided score.py evaluation script.
A rule-based parser using only the Python standard library. Category comes from ordered keyword checks (more specific products such as "pouch" first). Quantity is found after removing phone numbers, sizes and specs (GSM, micron), with support for lakh, hazaar, thousand and k. Unit, GSM, micron and city come from regex and a fixed city list.

# Score on my_tests.jsonl (44 examples)
| Field | Score |
|---|---|
| category | 97.7% |
| quantity | 95.5% |
| unit | 97.7% |
| gsm, micron | 100% |
| location | 97.7% |
| all fields correct | 90.9% (40/44) |

I adjusted the rules using the first 40 examples, and many share a similar pattern, so accuracy on real messages will likely be lower.

# 3 messages the parser gets wrong
1. "hard paper sheet 1,50,000 kg 200 micron reqrmnt Pune": returns film, expected corrugated_box. The word "sheet" is treated as film.
2. "das hazaar bopp bags chahiye": returns no quantity, expected 10000. Numbers written as words are not handled.
3. "need 1 crore pouches": returns 1, expected 10000000. "crore" is not a known multiplier.
4. # reasons - lisst is a typo and can be parsed as acronym but most probably key will not flag it as its not a important part of the key in the sentence.

# Why it happens: The keyword rule automatically assigns unit = "pcs" if the word "bags" appears anywhere in the message text. Even though the buyer is only asking for a price list with no order quantity specified, the parser mistakenly assumes an item unit.
# 2 Expected vs. Got: Expected quantity: 20000, unit: 'pcs', but got quantity: 50000, unit: 'kg'.

# Why it happens: The rule-based number extractor encountered the number 50 tied to the weight unit (kg) early in the string and prioritized it over the actual order quantity (20000 pcs), violating the rule that fill weights should be ignored.

# 3 Expected vs. Got: Expected quantity: 50000, unit: 'kg', but got a massively inflated quantity (50000000).

# Why it happens: The quantity fallback or regex pattern accidentally triggered a scaling multiplier on the flat number 50000 because of an overlapping pattern check for Indian number words (lac/hazaar).

# 4. What You Would Do Differently With 1,000 Real Labelled Examples
We can use Ai agents and automation for segmenataion, make a model and train it using randome forest to clearly identify keys. With 1,000 real-world labelled examples, we would transition away from pure regex heuristics to a hybrid architecture. Specifically, we would fine-tune a small, lightweight local transformer or use a structured extraction framework (like Pydantic-based JSON extraction with a local LLM) combined with deterministic regex post-processing rules. This would allow the system to handle messy human semantics, slang, and brand-new phrasing variations much more robustly than rigid keyword matching.
# So With 1,000 real labelled examples
I would split them into development and held-out test sets, and study the errors by field. I would train a simple text classifier for category (for example TF-IDF with logistic regression), keep rules for GSM and micron, and compare an LLM-based extractor on accuracy, cost and speed.
We can use Ai agents and automation for segmenataion, make a model and train it using randome forest to clearly identify keys. With 1,000 real-world labelled examples, we would transition away from pure regex heuristics to a hybrid architecture. Specifically, we would fine-tune a small, lightweight local transformer or use a structured extraction framework (like Pydantic-based JSON extraction with a local LLM) combined with deterministic regex post-processing rules. This would allow the system to handle messy human semantics, slang, and brand-new phrasing variations much more robustly than rigid keyword matching.

# 5. How You Would Know It Is Working Once Real Buyers Use It
Missing Field Rate Tracking: Monitor the percentage of incoming production RFQs where critical fields (category or quantity) return None. Sudden spikes indicate shifts in buyer slang or unhandled terminology.
# VIMP Human-in-the-Loop Sales Review: Track how often sales representatives have to manually override or correct parsed fields before matching suppliers, establishing a feedback loop to continuously expand our test suite.
Conversion Funnel Metrics: Measure whether faster, cleaner RFQ structuring improves overall marketplace response times and supplier matching conversion rates.

# 6. Knowing it works with real buyers
I would log each message with the parsed output, and track how often the sales team corrects each field. I would also track how many messages have missing fields, review a random sample every week, and add the failures to the test set.

# 7. Tools used (USE of AI )
Python, and AI agents for automation and code assistance.
Claude (AI) reviewed the code, helped fix the quantity, category and unit rules, and drafted this note.

In understanding the Company's work flow, Also to generate the samples automation, Prechecking the scores before running parser code and  To generate the automation and testing score with a given score.py using python Automation, And Python code automation by AI-agents as assistance.

VS Code local development environment running Python 3.10+. (For Github. direct testing and editing as its directly linked to PC's hardware folder0
AI assistance (Claude, Gemini, and GPT-family models) used for Python script structuring, loop/regex automation, indentation handling, and writing mismatch-detection scripts (fully reviewed, tested, and owned by the author).
