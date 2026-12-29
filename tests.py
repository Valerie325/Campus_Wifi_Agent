# ==========================================
# TESTING THE CAMPUS WI-FI DIAGNOSTIC AGENT
# ==========================================

from rules import create_facts, forward_chaining
from bayesian import bayesian_update
from decision import make_decision


def run_tests():

    print("\nCAMPUS WI-FI AGENT TESTING")
    print("=" * 55)

    passed = 0
    failed = 0

    def check(test_name, actual, expected, condition):
        nonlocal passed, failed

        status = "PASS" if condition else "FAIL"

        print(f"\nTest: {test_name}")
        print("Expected:", expected)
        print("Actual:", actual)
        print("Result:", status)

        if condition:
            passed += 1
        else:
            failed += 1

    # TEST 1: Missing login evidence must not trigger R1

    observations = {
        "wifi_connected": True,
        "login_failed": None,
        "multiple_reports": True,
        "wifi_visible": True
    }

    facts = create_facts(observations)
    inferred, trace = forward_chaining(facts)

    check(
        "Unknown login evidence does not trigger R1",
        "check_login_portal" in inferred,
        False,
        "check_login_portal" not in inferred
    )

    # TEST 2: Forward chaining reaches a fixed point

    observations = {
        "wifi_connected": True,
        "login_failed": True,
        "multiple_reports": True,
        "wifi_visible": True
    }

    facts = create_facts(observations)
    inferred, trace = forward_chaining(facts)

    check(
        "Forward chaining derives escalation",
        "escalate_to_it" in inferred,
        True,
        "escalate_to_it" in inferred
    )

    # TEST 3: One failed login

    probability = bayesian_update(
        login_failed=True
    )

    check(
        "Bayesian update with one failed login",
        round(probability, 4),
        0.4857,
        abs(probability - 0.4857142857) < 0.0001
    )

    # TEST 4: Failed login and multiple reports

    probability = bayesian_update(
        login_failed=True,
        multiple_reports=True
    )

    check(
        "Bayesian update with two observations",
        round(probability, 4),
        0.8151,
        abs(probability - 0.8150684932) < 0.0001
    )

    # TEST 5: No observations

    probability = bayesian_update()

    check(
        "Unknown observations retain the prior",
        round(probability, 4),
        0.1000,
        abs(probability - 0.10) < 0.0001
    )

    # TEST 6: Confirmed successful login

    probability = bayesian_update(
        login_failed=False
    )

    check(
        "Successful login lowers outage probability",
        round(probability, 4),
        0.0182,
        abs(probability - 0.0181818182) < 0.0001
    )

    # TEST 7: Low outage probability recommends monitoring

    decision = make_decision(0.10)

    check(
        "Low outage probability recommends monitoring",
        decision["recommendation"],
        "MONITOR",
        decision["recommendation"] == "MONITOR"
    )

    # TEST 8: High outage probability recommends escalation

    decision = make_decision(0.8151)

    check(
        "High outage probability recommends escalation",
        decision["recommendation"],
        "ESCALATE TO IT FOR REVIEW",
        decision["recommendation"] == "ESCALATE TO IT FOR REVIEW"
    )

    # SUMMARY

    print("\n" + "=" * 55)
    print("TEST SUMMARY")
    print("=" * 55)

    print("Tests passed:", passed)
    print("Tests failed:", failed)
    print("Total tests:", passed + failed)

    if failed == 0:
        print("\nALL TESTS PASSED!")
    else:
        print("\nSOME TESTS FAILED. CHECK THE CODE.")

    return failed == 0


if __name__ == "__main__":
    run_tests()