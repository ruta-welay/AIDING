def calculate_profile(answers):
    """
    answers: dict with keys 'Q1' to 'Q12', values 1–5
    Returns: profile scores and dominant profile(s)
    """
    profile_scores = {
        "Analytical Builder": 0,
        "Creative Explorer": 0,
        "Practical Solver": 0,
        "Structured Planner": 0
    }

    # Analytical Builder
    profile_scores["Analytical Builder"] += answers["Q1"]
    profile_scores["Analytical Builder"] += answers["Q7"] * 0.5
    profile_scores["Analytical Builder"] += answers["Q8"]
    profile_scores["Analytical Builder"] += answers["Q9"]

    # Creative Explorer
    profile_scores["Creative Explorer"] += answers["Q2"]
    profile_scores["Creative Explorer"] += answers["Q5"]
    profile_scores["Creative Explorer"] += answers["Q10"]

    # Practical Solver
    profile_scores["Practical Solver"] += answers["Q3"]
    profile_scores["Practical Solver"] += answers["Q7"] * 0.5
    profile_scores["Practical Solver"] += answers["Q11"]

    # Structured Planner
    profile_scores["Structured Planner"] += answers["Q4"]
    profile_scores["Structured Planner"] += answers["Q6"]
    profile_scores["Structured Planner"] += answers["Q12"]

    max_score = max(profile_scores.values())

    # Tie detection (within 2 points)
    top_profiles = [
        profile for profile, score in profile_scores.items()
        if max_score - score <= 2
    ]

    return profile_scores, top_profiles