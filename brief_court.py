# v0.4.0
# { "Depends": "py-genlayer:kzybg95x1gn21dw72m7hyg0maaap04n4nx55j9yt6fkdqxtz6bz0" }
import genlayer as gl

import json

class BriefCourt(gl.contract.Contract):
    cases_json: str

    def __init__(self):
        self.cases_json = "[]"

    @gl.public.write
    def open_case(self, brief: str, criteria: str, deliverable: str) -> None:
        prompt = f"""
You are a neutral judge for a freelance delivery dispute.

BRIEF:
{brief}

CRITERIA:
{criteria}

DELIVERABLE:
{deliverable}

Respond with exactly one word: PASS if the deliverable meets the criteria, FAIL if it does not. No punctuation, no explanation.
"""

        def get_verdict():
            result = gl.nondet.exec_prompt(prompt)
            result = result.replace("```", "")
            return result.strip().upper()

        result = gl.eq_principle.prompt_comparative(
            get_verdict, "The verdict has to be exactly PASS or FAIL and must reflect whether the deliverable meets the stated criteria"
        )
        verdict = result.strip().upper().strip(".")
        assert verdict in ("PASS", "FAIL")

        cases = json.loads(self.cases_json)
        cases.append({
            "brief": brief,
            "criteria": criteria,
            "deliverable": deliverable,
            "verdict": verdict,
        })
        self.cases_json = json.dumps(cases)

    @gl.public.view
    def get_case(self, case_id: str) -> str:
        cases = json.loads(self.cases_json)
        return json.dumps(cases[int(case_id)])

    @gl.public.view
    def case_count(self) -> str:
        cases = json.loads(self.cases_json)
        return str(len(cases))
