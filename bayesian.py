# ==========================================
# BAYESIAN REASONING
# CAMPUS WI-FI DIAGNOSTIC AGENT
# ==========================================

PRIOR_OUTAGE = 0.10

P_LOGIN_FAILURE_OUTAGE = 0.85
P_LOGIN_FAILURE_NO_OUTAGE = 0.10

P_MANY_REPORTS_OUTAGE = 0.70
P_MANY_REPORTS_NO_OUTAGE = 0.15


def bayesian_update(login_failed=None, multiple_reports=None):
    """
    Calculate the probability of an outage
    using the observations available.

    None means the observation is unknown.
    """

    outage_weight = PRIOR_OUTAGE
    no_outage_weight = 1 - PRIOR_OUTAGE

    if login_failed is True:
        outage_weight *= P_LOGIN_FAILURE_OUTAGE
        no_outage_weight *= P_LOGIN_FAILURE_NO_OUTAGE

    elif login_failed is False:
        outage_weight *= (1 - P_LOGIN_FAILURE_OUTAGE)
        no_outage_weight *= (1 - P_LOGIN_FAILURE_NO_OUTAGE)

    if multiple_reports is True:
        outage_weight *= P_MANY_REPORTS_OUTAGE
        no_outage_weight *= P_MANY_REPORTS_NO_OUTAGE

    elif multiple_reports is False:
        outage_weight *= (1 - P_MANY_REPORTS_OUTAGE)
        no_outage_weight *= (1 - P_MANY_REPORTS_NO_OUTAGE)

    total_weight = outage_weight + no_outage_weight

    if total_weight == 0:
        raise ValueError("Evidence has zero probability under the model.")

    posterior = outage_weight / total_weight

    return posterior