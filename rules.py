# ==========================================
# CAMPUS WI-FI DIAGNOSTIC AGENT
# Knowledge Base and Rule Engine
# ==========================================

# Four rules from DCIT 313 Lecture 4

RULES = [
    {
        "id": "R1",
        "premises": {"wifi_connected", "login_failed"},
        "conclusion": "check_login_portal"
    },
    {
        "id": "R2",
        "premises": {"wifi_not_visible"},
        "conclusion": "check_coverage"
    },
    {
        "id": "R3",
        "premises": {"check_login_portal", "multiple_reports"},
        "conclusion": "escalate_to_it"
    },
    {
        "id": "R4",
        "premises": {"check_coverage", "multiple_reports"},
        "conclusion": "escalate_to_it"
    }
]


def create_facts(observations):
    """Convert confirmed observations into known facts."""

    facts = set()

    if observations.get("wifi_connected") is True:
        facts.add("wifi_connected")

    if observations.get("wifi_connected") is False:
        facts.add("wifi_not_connected")

    if observations.get("login_failed") is True:
        facts.add("login_failed")

    if observations.get("multiple_reports") is True:
        facts.add("multiple_reports")

    if observations.get("wifi_visible") is False:
        facts.add("wifi_not_visible")

    return facts


def forward_chaining(initial_facts):
    """Apply rules until no new facts can be inferred."""

    facts = set(initial_facts)
    trace = []
    fired_rules = set()

    while True:
        new_fact_added = False

        for rule in RULES:

            rule_id = rule["id"]
            premises = rule["premises"]
            conclusion = rule["conclusion"]

            if (
                premises.issubset(facts)
                and rule_id not in fired_rules
            ):

                fired_rules.add(rule_id)

                if conclusion not in facts:
                    facts.add(conclusion)
                    new_fact_added = True

                    trace.append({
                        "rule": rule_id,
                        "conclusion": conclusion
                    })

        if not new_fact_added:
            break

    return facts, trace