import re
from skills import SKILLS
from resume_data import RESUMES, JOBS

def build_patterns(use_aliases=True):

    lookup = {}

    # Build the complete skill lookup dictionary

    for standard_skill, aliases in SKILLS.items():

        names = [standard_skill]

        if use_aliases:

            names.extend(aliases)

        for name in names:

            key = name.casefold()

            if key in lookup and lookup[key] != standard_skill:

                raise ValueError(
                    f"Conflicting skill alias: {name}"
                )

            lookup[key] = standard_skill

    # Sort skill names once after completing the loop

    sorted_names = sorted(
        lookup,
        key=len,
        reverse=True
    )

    # Compile the regular expression once

    pattern = re.compile(

        r"(?<![\w+#.])(?:"

        + "|".join(
            re.escape(name)
            for name in sorted_names
        )

        + r")(?![\w+#])",

        re.IGNORECASE
    )

    return lookup, pattern

BASIC_LOOKUP, BASIC_PATTERN = build_patterns(False)

SKILL_LOOKUP, SKILL_PATTERN = build_patterns(True)

def extract_skills(text, use_aliases=True):

    if not text or not text.strip():

        return set()


    # Remove unnecessary whitespace

    text = " ".join(text.split())


    # Avoid common non-programming expressions

    text = re.sub(

        r"\bR\s*&\s*D\b|\bgo[\s-]+live\b",

        " ",

        text,

        flags=re.IGNORECASE

    )


    if use_aliases:

        lookup = SKILL_LOOKUP

        pattern = SKILL_PATTERN

    else:

        lookup = BASIC_LOOKUP

        pattern = BASIC_PATTERN


    extracted = set()


    for match in pattern.finditer(text):

        original_word = match.group()

        key = original_word.casefold()

        standard_skill = lookup[key]


        # Handle ambiguous short programming names

        if key in {"c", "r", "go"}:

            if original_word != standard_skill:

                continue


        extracted.add(standard_skill)


    return extracted

# Extract resume skills once

RESUME_SKILLS = {

    resume_id: extract_skills(text)

    for resume_id, text in RESUMES.items()

}


# Extract mandatory job skills once

JOB_SKILLS = {

    job_id: extract_skills(job["required"])

    for job_id, job in JOBS.items()

}


# Validate mandatory job skills

for job_id, job in JOBS.items():

    expected = {

        skill.strip()

        for skill in job["required"].split(",")

        if skill.strip()

    }

    if not expected or expected != JOB_SKILLS[job_id]:

        raise ValueError(
            f"Invalid mandatory skills for {job_id}"
        )


# Generate skill-gap report

def skill_gap(job_id, resume_id):

    if job_id not in JOBS:

        raise ValueError("Unknown job ID")


    if resume_id not in RESUMES:

        raise ValueError("Unknown resume ID")


    required = JOB_SKILLS[job_id]

    available = RESUME_SKILLS[resume_id]


    matched = required.intersection(available)

    missing = required.difference(available)


    coverage = (

        len(matched) / len(required)

    ) * 100


    return {

        "job_id": job_id,

        "job_role": JOBS[job_id]["role"],

        "resume_id": resume_id,

        "required_skills": sorted(required),

        "matched_skills": sorted(matched),

        "missing_skills": sorted(missing),

        "total_required": len(required),

        "total_matched": len(matched),

        "total_missing": len(missing),

        "coverage_percentage": round(coverage, 2),

        "note": (
            "For human review only. Missing skills indicate "
            "skills not identified in the resume text."
        )

    }