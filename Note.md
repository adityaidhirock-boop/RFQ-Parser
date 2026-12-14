# RFQ Parser: Note

## Approach
A rule-based parser using only the Python standard library. Category comes from ordered keyword checks (more specific products such as "pouch" first). Quantity is found after removing phone numbers, sizes and specs (GSM, micron), with support for lakh, hazaar, thousand and k. Unit, GSM, micron and city come from regex and a fixed city list.

## Score on my_tests.jsonl (44 examples)
| Field | Score |
|---|---|
| category | 97.7% |
| quantity | 95.5% |
| unit | 97.7% |
| gsm, micron | 100% |
| location | 97.7% |
| all fields correct | 90.9% (40/44) |

I adjusted the rules using the first 40 examples, and many share a similar pattern, so accuracy on real messages will likely be lower.

## 3 messages the parser gets wrong
1. "hard paper sheet 1,50,000 kg 200 micron reqrmnt Pune": returns film, expected corrugated_box. The word "sheet" is treated as film.
2. "das hazaar bopp bags chahiye": returns no quantity, expected 10000. Numbers written as words are not handled.
3. "need 1 crore pouches": returns 1, expected 10000000. "crore" is not a known multiplier.

## With 1,000 real labelled examples
I would split them into development and held-out test sets, and study the errors by field. I would train a simple text classifier for category (for example TF-IDF with logistic regression), keep rules for GSM and micron, and compare an LLM-based extractor on accuracy, cost and speed.

## Knowing it works with real buyers
I would log each message with the parsed output, and track how often the sales team corrects each field. I would also track how many messages have missing fields, review a random sample every week, and add the failures to the test set.

## Tools used (USE of AI )
Python, and AI agents for automation and code assistance.
Claude (AI) reviewed the code, helped fix the quantity, category and unit rules, and drafted this note.

In understanding the Company's work flow, Also to generate the samples automation, Prechecking the scores before running parser code and  To generate the automation and testing score with a given score.py using python Automation, And Python code automation by AI-agents as assistance.
