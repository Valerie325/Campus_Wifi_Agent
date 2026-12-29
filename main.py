# ==========================================
# CAMPUS WI-FI DIAGNOSTIC AI AGENT
# MAIN PROGRAM
# DCIT 313
# ==========================================

from rules import create_facts, forward_chaining
from bayesian import bayesian_update
from decision import make_decision


def run_agent(
    wifi_connected=None,
    login_failed=None,
    multiple_reports=None,
    wifi_visible=None
):

    print("\n" + "=" * 55)
    print("       CAMPUS WI-FI DIAGNOSTIC AI AGENT")
    print("=" * 55)

    # STAGE 1: OBSERVE

    observations = {
        "wifi_connected": wifi_connected,
        "login_failed": login_failed,
        "multiple_reports": multiple_reports,
        "wifi_visible": wifi_visible
    }

    print("\nSTAGE 1: OBSERVATIONS")

    for name, value in observations.items():
        print(f"{name}: {value}")

    # STAGE 2: ENCODE

    print("\nSTAGE 2: INITIAL FACTS")

    initial_facts = create_facts(observations)

    for fact in sorted(initial_facts):
        print("-", fact)

    if not initial_facts:
        print("No confirmed facts available.")

    # STAGE 3: INFER

    print("\nSTAGE 3: FORWARD CHAINING")

    inferred_facts, trace = forward_chaining(initial_facts)

    if trace:
        for step in trace:
            print(
                f"{step['rule']} fired -> "
                f"{step['conclusion']}"
            )
    else:
        print("No rules fired.")

    print("\nAll known and inferred facts:")

    for fact in sorted(inferred_facts):
        print("-", fact)

    # STAGE 4: BAYESIAN REASONING

    print("\nSTAGE 4: BAYESIAN REASONING")

    posterior = bayesian_update(
        login_failed=login_failed,
        multiple_reports=multiple_reports
    )

    print(f"Estimated outage probability: {posterior:.4f}")
    print(f"Estimated outage probability: {posterior * 100:.2f}%")

    # STAGE 5: DECISION

    print("\nSTAGE 5: DECISION-MAKING")

    decision = make_decision(posterior)

    print(f"Monitor expected loss: {decision['monitor_loss']:.4f}")
    print(f"Escalate expected loss: {decision['escalate_loss']:.4f}")

    print("Recommendation:", decision["recommendation"])

    # STAGE 6: RULE AND PROBABILITY COMPARISON

    print("\nSTAGE 6: REASONING REVIEW")

    rule_recommends_escalation = (
        "escalate_to_it" in inferred_facts
    )

    probability_recommends_escalation = (
        decision["recommendation"] == "ESCALATE TO IT FOR REVIEW"
    )

    if rule_recommends_escalation == probability_recommends_escalation:
        print("Rule and probability recommendations agree.")
    else:
        print("WARNING: Rule and probability recommendations disagree.")
        print("Human review is required.")

    print("\nFINAL EXPLANATION")

    if posterior >= 0.5:
        print(
            "The probability model estimates that a wider outage "
            "is more likely than not under the model assumptions."
        )
    else:
        print(
            "The probability model estimates that a wider outage "
            "is less likely than not under the model assumptions."
        )

    print(
        "This is a teaching simulation using synthetic assumptions. "
        "It is not a confirmed diagnosis of University Wi-Fi."
    )

    print("\n" + "=" * 55)

    return {
        "observations": observations,
        "initial_facts": initial_facts,
        "inferred_facts": inferred_facts,
        "trace": trace,
        "posterior": posterior,
        "decision": decision
    }


if __name__ == "__main__":

    run_agent(
        wifi_connected=True,
        login_failed=True,
        multiple_reports=True,
        wifi_visible=True
    )