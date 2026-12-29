# ==========================================
# DECISION-MAKING MODULE
# CAMPUS WI-FI DIAGNOSTIC AGENT
# ==========================================

MISSED_OUTAGE_COST = 8
FALSE_ESCALATION_COST = 2


def make_decision(posterior):
    """
    Compare expected losses and recommend
    monitoring or escalation for human review.
    """

    monitor_loss = MISSED_OUTAGE_COST * posterior

    escalate_loss = (
        FALSE_ESCALATION_COST * (1 - posterior)
    )

    if monitor_loss <= escalate_loss:
        recommendation = "MONITOR"
    else:
        recommendation = "ESCALATE TO IT FOR REVIEW"

    return {
        "monitor_loss": monitor_loss,
        "escalate_loss": escalate_loss,
        "recommendation": recommendation
    }