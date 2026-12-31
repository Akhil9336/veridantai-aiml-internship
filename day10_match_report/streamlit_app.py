# Import required libraries

import json

from pathlib import Path

import requests

import streamlit as st


# Configure the Streamlit page

st.set_page_config(

    page_title="MatchLens | Resume Analytics",

    page_icon="📊",

    layout="wide"

)


# Define the FastAPI endpoint

API_URL = "http://127.0.0.1:8000/match-report"


# Locate the matching data

DATA_PATH = Path(__file__).with_name("report_data.json")


# Load available job roles

@st.cache_data
def load_job_roles():

    with DATA_PATH.open("r", encoding="utf-8") as file:

        data = json.load(file)

    return {

        job_id: job["role"]

        for job_id, job in data["jobs"].items()

    }


job_roles = load_job_roles()


# Application heading

st.title("MatchLens")

st.subheader("Explainable Resume Matching")

st.caption(

    "Explore textual similarity, technical skill coverage "
    "and individual resume matching reports."

)


# Sidebar settings

with st.sidebar:

    st.header("Report Settings")


    # Select a job role

    selected_job = st.selectbox(

        "Select Job Role",

        options=list(job_roles),

        format_func=lambda job_id: job_roles[job_id]

    )


    # Select the number of results

    top_k = st.slider(

        "Number of Results",

        min_value=1,

        max_value=10,

        value=3

    )


    # Generate report button

    generate = st.button(

        "Generate Match Report",

        type="primary",

        use_container_width=True

    )


    st.divider()


    st.markdown("### Dataset Overview")

    st.write("20 fictional resumes")

    st.write("5 professional roles")

    st.write("61 standard technical skills")


    st.divider()


    st.caption(

        "This application uses fictional resume data "
        "and supports human review."

    )


# Store results across Streamlit reruns

if "report" not in st.session_state:

    st.session_state.report = None


# Send the API request

if generate:

    payload = {

        "job_id": selected_job,

        "top_k": top_k

    }


    try:

        with st.spinner("Generating matching reports..."):

            response = requests.post(

                API_URL,

                json=payload,

                timeout=30

            )

            # Raise an exception for unsuccessful requests

            response.raise_for_status()

            # Store the API response

            st.session_state.report = response.json()


    except requests.RequestException as error:

        st.session_state.report = None

        st.error(

            f"Unable to retrieve reports. "
            f"Check the FastAPI server. {error}"

        )


# Retrieve the saved response

data = st.session_state.report


# Display instructions before generating a report

if data is None:

    st.info(

        "Select a job role and generate a match report "
        "using the settings panel."

    )


# Prevent displaying results from previous settings

elif (

    data["job_id"] != selected_job

    or data["total_results"] != top_k

):

    st.info(

        "Report settings have changed. "
        "Generate a new report."

    )


# Display matching reports

else:

    st.divider()

    st.header(data["job_role"])

    results = data["results"]


    # Create summary metrics

    col1, col2, col3 = st.columns(3)


    col1.metric(

        "Resumes Displayed",

        len(results)

    )


    col2.metric(

        "Hybrid Weight",

        f'{data["selected_weight"]:.0%}'

    )


    col3.metric(

        "Skill Coverage Weight",

        f'{1 - data["selected_weight"]:.0%}'

    )


    st.divider()

    st.subheader("Ranked Match Reports")


    # Display the report of each resume

    for item in results:

        with st.container(border=True):

            st.subheader(

                f'#{item["rank"]} — Resume '
                f'{item["resume_id"]}'

            )


            # Create three score columns

            score1, score2, score3 = st.columns(3)


            score1.metric(

                "Combined Score",

                f'{item["combined_score"]:.2%}'

            )


            score2.metric(

                "Hybrid Similarity",

                f'{item["hybrid_score"]:.2%}'

            )


            score3.metric(

                "Skill Coverage",

                f'{item["skill_coverage"]:.2%}'

            )


            # Visualize combined score

            st.progress(item["combined_score"])


            # Create two skill sections

            matched_col, missing_col = st.columns(2)


            with matched_col:

                matched = item["matched_skills"]

                st.markdown(

                    f"#### Matched Skills ({len(matched)})"

                )

                st.success(

                    ", ".join(matched)

                    if matched else "None identified"

                )


            with missing_col:

                missing = item["missing_skills"]

                st.markdown(

                    f"#### Missing Skills ({len(missing)})"

                )

                st.warning(

                    ", ".join(missing)

                    if missing else "None identified"

                )


            # Display plain-English explanation

            st.markdown("#### Match Explanation")

            st.write(item["reason"])


    # Display responsible use guidance

    st.info(data["note"])