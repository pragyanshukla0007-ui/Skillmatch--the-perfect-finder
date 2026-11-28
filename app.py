import streamlit as st
from pdf_parser import audit_resume_structure, extract_resume_text
from recommender import (
    analyze_job_description,
    analyze_resume,
    build_job_links,
    build_report_html,
    build_report_markdown,
    skill_present,
)
from roles_data import CAREER_ROLES, SKILL_ALIASES

st.set_page_config(
    page_title="SkillMatch | Career Recommender & Resume Analyzer for Students",
    page_icon="🎯",
    layout="wide",
)

st.title("🎯 SkillMatch: Career Recommender & Resume Analyzer for Students")
st.caption(
    "Analyze resume skill coverage across career tracks, explore matching job & internship listings, "
    "and follow structured project roadmaps."
)

SAMPLE_RESUME = (
    "b.c.a student skilled in python, sql, pandas, numpy, statistics, and git. "
    "built a student grade prediction model and sales dashboard using python and sql. "
    "github.com/example-student linkedin.com/in/example-student student@example.com"
)

with st.sidebar:
    st.header("Controls")
    selected_roles = st.multiselect(
        "Career roles to evaluate",
        options=list(CAREER_ROLES.keys()),
        default=list(CAREER_ROLES.keys()),
    )
    preferred_location = st.text_input("Preferred job location", value="India")
    use_sample = st.checkbox("Use built-in sample student resume (for quick demo)")
    custom_jd = st.text_area(
        "Optional: Paste a Job Description",
        placeholder="Paste target role requirements here to compare skill fit...",
        height=120,
    )

uploaded_file = None if use_sample else st.file_uploader("Upload your resume (PDF)", type=["pdf"])

resume_text = ""
page_count = 1

if use_sample:
    resume_text = SAMPLE_RESUME
    page_count = 1
elif uploaded_file is not None:
    resume_text, page_count = extract_resume_text(uploaded_file)
    if not resume_text:
        st.error(
            "No selectable text could be extracted from this PDF. If it is a scanned or image-based PDF, "
            "export it as a text-based PDF first."
        )
        st.stop()

if resume_text:
    if not selected_roles:
        st.warning("Select at least one career role in the sidebar to view recommendations.")
        st.stop()

    filtered_roles = {role: CAREER_ROLES[role] for role in selected_roles}
    results = analyze_resume(resume_text, filtered_roles, SKILL_ALIASES)
    audit = audit_resume_structure(resume_text, page_count)
    top_match = results[0]

    all_known_skills = sorted({s for info in CAREER_ROLES.values() for s in info["skills"]})
    detected = sum(1 for s in all_known_skills if skill_present(s, resume_text, SKILL_ALIASES))

    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Top Career Fit", top_match["role"], f"{top_match['score']}% match")
    m2.metric("Readiness Stage", top_match["readiness"])
    m3.metric("Recognized Skills", f"{detected} / {len(all_known_skills)}")
    m4.metric("Word Count", f"{audit['word_count']} words", f"{page_count} page(s)")

    tab_roles, tab_jobs, tab_audit, tab_jd = st.tabs(
        [
            "📊 Role Matches & Roadmaps",
            "🔗 Matching Job Offers",
            "📄 Resume Health Check",
            "💼 Job Description Matcher",
        ]
    )

    with tab_roles:
        st.subheader("Role Comparison")
        st.dataframe(
            [
                {
                    "Role": r["role"],
                    "Match %": r["score"],
                    "Readiness": r["readiness"],
                    "Matched": len(r["matched"]),
                    "Missing": len(r["missing"]),
                    "Next Skill to Learn": r["priority_skills"][0] if r["priority_skills"] else "—",
                }
                for r in results
            ],
            width="stretch",
            hide_index=True,
        )

        for item in results:
            st.markdown(f"**{item['role']} — {item['score']}% ({item['readiness']})**")
            st.progress(min(max(item["score"] / 100.0, 0.0), 1.0))

        st.subheader("Detailed Roadmaps & Project Ideas")
        for item in results:
            with st.expander(
                f"{item['role']} — {item['score']}% Match ({item['readiness']})",
                expanded=(item["role"] == top_match["role"]),
            ):
                st.write("**Matched skills:**", ", ".join(item["matched"]) if item["matched"] else "None detected")
                st.write("**Missing skills:**", ", ".join(item["missing"]) if item["missing"] else "All listed skills found!")
                if item["priority_skills"]:
                    st.info("**Priority skills to tackle first:** " + ", ".join(item["priority_skills"]))
                st.write("**Recommended roadmap:**", item["roadmap"])
                st.write("**Suggested portfolio projects:**")
                for proj in item["projects"]:
                    st.write(f"- {proj}")

    with tab_jobs:
        st.subheader(f"Recommended Job & Internship Searches for {top_match['role']}")
        matched_preview = ", ".join(top_match["matched"][:4]) if top_match["matched"] else "entry-level skills"
        st.write(
            f"Tailored using your top career fit (**{top_match['role']}**), matched resume skills "
            f"(**{matched_preview}**), and location (**{preferred_location or 'India'}**):"
        )

        job_cards = build_job_links(top_match, preferred_location)
        for card in job_cards:
            with st.container(border=True):
                st.markdown(f"### {card['title']}")
                st.caption(f"Search keywords: `{card['query']}` • Location: `{card['location']}`")
                btn_cols = st.columns(len(card["links"]))
                for idx, (platform, url) in enumerate(card["links"].items()):
                    btn_cols[idx].link_button(f"Open on {platform}", url, width="stretch")

    with tab_audit:
        st.subheader("Section & Profile Completeness")
        sec_cols = st.columns(4)
        for idx, (sec_name, present) in enumerate(audit["sections"].items()):
            sec_cols[idx].metric(sec_name, "Present" if present else "Missing")

        link_status = (
            f"GitHub: {'Yes' if audit['has_github'] else 'No'} | "
            f"LinkedIn: {'Yes' if audit['has_linkedin'] else 'No'} | "
            f"Email: {'Yes' if audit['has_email'] else 'No'}"
        )
        st.write("**Contact & Portfolio Signals:**", link_status)

        if audit["tips"]:
            st.subheader("Actionable Resume Improvements")
            for tip in audit["tips"]:
                st.write(f"- {tip}")
        else:
            st.success("Core sections and profile links look solid!")

    with tab_jd:
        if custom_jd.strip():
            jd_res = analyze_job_description(resume_text, custom_jd, all_known_skills, SKILL_ALIASES)
            if jd_res["jd_skills"]:
                st.metric("Job Description Keyword Match", f"{jd_res['score']}%")
                st.progress(min(max(jd_res["score"] / 100.0, 0.0), 1.0))
                st.write("**Matched JD skills:**", ", ".join(jd_res["matched"]) if jd_res["matched"] else "None")
                st.write("**Missing JD skills:**", ", ".join(jd_res["missing"]) if jd_res["missing"] else "None")
            else:
                st.info("No tracked skills were detected in the pasted job description.")
        else:
            st.info("Paste a job description in the sidebar to see how well your resume aligns with a specific posting.")

    st.divider()
    dl1, dl2 = st.columns(2)
    with dl1:
        st.download_button(
            label="⬇️ Download Report (.md)",
            data=build_report_markdown(results, page_count),
            file_name="career_recommendation_report.md",
            mime="text/markdown",
            width="stretch",
        )
    with dl2:
        st.download_button(
            label="⬇️ Download Printable Report (.html)",
            data=build_report_html(results, page_count),
            file_name="career_recommendation_report.html",
            mime="text/html",
            width="stretch",
        )
