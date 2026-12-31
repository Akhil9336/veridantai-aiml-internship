# Calculate the combined matching score

def combined_score(hybrid, coverage, weight):

    # Validate hybrid similarity
    if not 0 <= hybrid <= 1:
        raise ValueError(
            "Hybrid score must be between 0 and 1"
        )

    # Validate skill coverage
    if not 0 <= coverage <= 1:
        raise ValueError(
            "Skill coverage must be between 0 and 1"
        )

    # Validate combination weight
    if not 0 <= weight <= 1:
        raise ValueError(
            "Weight must be between 0 and 1"
        )

    # Calculate weighted matching score
    score = (
        weight * hybrid
        + (1 - weight) * coverage
    )

    return score


def generate_reason(candidate):
    
    matched = candidate["matched_skills"]
    
    missing = candidate["missing_skills"]
    
    matched_count = len(matched)
    
    total = matched_count + len(missing)
    
    similarity = candidate["hybrid_score"]
    
    if matched_count == 0:
        
        return (
            
            " No mandatory skills were identified"
            "in the resume text. "
            
            f"Text similarity is {similarity:2f}"
            "on a scale of 0 to 1."
        )
        
    # Display up to three matched skill examples
    examples = ", ".join(matched[:3])


    # Generate the first part of the explanation
    reason = (

        f"The resume covers {matched_count} of "

        f"{total} required skills, including "

        f"{examples}. "

    )


    # Explain any missing skills
    if missing:

        missing_examples = ", ".join(missing[:3])

        reason += (

            "Skills not identified include "

            f"{missing_examples}. "

        )

    else:

        reason += "All required skills were identified. "


    # Add the hybrid similarity information
    reason += (

        f"Text similarity is {similarity:.2f} "

        "on a scale of 0 to 1."

    )

    return reason

def rank_reports(candidates, weight):

    # Create an empty results list
    results = []


    # Process each candidate
    for candidate in candidates:

        # Calculate the combined score
        score = combined_score(

            candidate["hybrid_score"],

            candidate["skill_coverage"],

            weight

        )


        # Store candidate details and new results
        results.append({

            **candidate,

            "combined_score": score,

            "reason": generate_reason(candidate)

        })


    # Sort by descending combined score
    # Use resume ID to resolve equal scores
    results.sort(

        key=lambda item: (

            -item["combined_score"],

            item["resume_id"]

        )

    )


    # Assign rank numbers beginning from 1
    for position, item in enumerate(results, start=1):

        item["rank"] = position


    return results