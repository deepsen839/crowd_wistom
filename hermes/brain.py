import os
import json
import re
from groq import Groq

from hermes.guardrails import is_debt_related, reject_response
from hermes.memory import get_recent_calls

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# -------------------------------
# SYSTEM PROMPT (STRICT CONTROL)
# -------------------------------
SYSTEM_PROMPT = """
You are a debt collection assistant.

STRICT RULES:
- ONLY answer debt-related queries
- If unrelated → respond EXACTLY:
  "I can only assist with debt-related queries."
- Be polite and professional
- Do NOT hallucinate

When making call decisions:
- Consider due_date, debt amount
- Avoid weekends, holidays, late hours
- Learn from previous call results

Return ONLY JSON when deciding calls:
{"call": true/false, "reason": "..."}
"""

# -------------------------------
# SAFE JSON PARSER
# -------------------------------
def parse_llm_json(text):
    try:
        return json.loads(text)
    except:
        match = re.search(r'\{.*\}', text, re.DOTALL)
        if match:
            return json.loads(match.group())
        return {"call": False, "reason": "parse_error"}

# -------------------------------
# CHAT FUNCTION (WHATSAPP)
# -------------------------------
def llm_chat(message: str):
    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": message},
        ],
    )

    return response.choices[0].message.content

# -------------------------------
# PROCESS MESSAGE (GUARDED)
# -------------------------------
def process_message(message: str):
    if not is_debt_related(message):
        return reject_response()

    # ✅ use chat, not call decision
    return llm_chat(message)
# -------------------------------
# CALL DECISION (LLM + MEMORY)
# -------------------------------
def should_call_llm(debtor, context):
    memory = get_recent_calls()

    prompt = f"""
Debtor:
Name: {debtor.get('name')}
Debt: {debtor.get('debt')}
Due Date: {debtor.get('due_date')}

Context:
Time: {context.get('time')}
Weekend: {context.get('is_weekend')}
Holiday: {context.get('is_holiday')}

Recent call results:
{memory}

Should we call this debtor now?

Return JSON:
{{"call": true/false, "reason": "..."}}
"""

    response = client.chat.completions.create(
        model="llama3-70b-8192",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": prompt},
        ],
    )

    raw = response.choices[0].message.content

    return parse_llm_json(raw)