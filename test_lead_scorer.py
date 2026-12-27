from lead_scorer import score_lead, tier_for

HOT = {
    "followers": "4200", "active_days_ago": "1", "paid_offer": "yes",
    "monthly_access": "yes", "platform": "both", "manual_payment": "yes",
    "has_checkout": "no", "telegram_found": "yes",
    "estimated_members": "45", "dms_open": "yes",
}


def test_hot_lead_is_tier_a():
    assert tier_for(score_lead(HOT)) == "A"


def test_checkout_system_is_penalized():
    row = {**HOT, "has_checkout": "yes", "manual_payment": "no"}
    assert score_lead(row) < score_lead(HOT)


def test_inactive_lead_is_tier_c():
    row = {**HOT, "active_days_ago": "60", "manual_payment": "no",
           "paid_offer": "no", "estimated_members": "0"}
    assert tier_for(score_lead(row)) == "C"
