from html import escape
import re
from typing import Optional
from urllib.parse import quote_plus


def _term_in_text(term: str, normalized_text: str) -> bool:
    cleaned = term.lower().strip()
    if not cleaned:
        return False
    escaped = re.escape(cleaned)
    pattern = rf"(?<![a-z0-9+#.]){escaped}(?![a-z0-9+#.])"
    return re.search(pattern, normalized_text) is not None


def skill_present(skill: str, normalized_text: str, aliases: Optional[dict] = None) -> bool:
    candidates = [skill]
    if aliases and skill.lower().strip() in aliases:
        candidates.extend(aliases[skill.lower().strip()])
    return any(_term_in_text(item, normalized_text) for item in candidates)


def readiness_label(score: float) -> str:
    if score >= 70:
        return "Strong Fit"
    if score >= 40:
        return "Developing Fit"
    return "Early Exploration"


def analyze_resume(
    normalized_text: str,
    roles_config: dict,
    aliases: Optional[dict] = None,
) -> list[dict]:
    results = []
    for role_name, info in roles_config.items():
        skills = info["skills"]
        matched = [s for s in skills if skill_present(s, normalized_text, aliases)]
        missing = [s for s in skills if s not in matched]
        score = round((len(matched) / len(skills)) * 100, 1) if skills else 0.0
        results.append({
            "role": role_name,
            "score": score,
            "readiness": readiness_label(score),
            "matched": matched,
            "missing": missing,
            "priority_skills": missing[:3],
            "search_titles": info.get("search_titles", [role_name]),
            "roadmap": info["roadmap"],
            "projects": info["projects"],
        })
    results.sort(key=lambda item: item["score"], reverse=True)
    return results


def build_job_links(top_role_result: dict, location: str = "India") -> list[dict]:
    loc = location.strip() or "India"
    matched_skills = top_role_result.get("matched", [])[:3]
    skills_phrase = " ".join(matched_skills)
    job_cards = []
    for title in top_role_result.get("search_titles", [top_role_result["role"]]):
        query = f"{title} {skills_phrase}".strip()
        q_enc = quote_plus(query)
        t_enc = quote_plus(title)
        l_enc = quote_plus(loc)
        slug = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")
        job_cards.append({
            "title": title,
            "query": query,
            "location": loc,
            "links": {
                "LinkedIn Jobs": f"https://www.linkedin.com/jobs/search/?keywords={q_enc}&location={l_enc}",
                "Indeed India": f"https://in.indeed.com/jobs?q={q_enc}&l={l_enc}",
                "Naukri": f"https://www.naukri.com/{slug}-jobs",
                "Internshala": f"https://internshala.com/internships/keywords-{t_enc}/",
            },
        })
    return job_cards


def analyze_job_description(
    resume_text: str,
    jd_text: str,
    all_skills: list[str],
    aliases: Optional[dict] = None,
) -> dict:
    jd_l = jd_text.lower()
    jd_skills = [s for s in all_skills if skill_present(s, jd_l, aliases)]
    matched = [s for s in jd_skills if skill_present(s, resume_text, aliases)]
    missing = [s for s in jd_skills if s not in matched]
    score = round((len(matched) / len(jd_skills)) * 100, 1) if jd_skills else 0.0
    return {
        "jd_skills": jd_skills,
        "matched": matched,
        "missing": missing,
        "score": score,
    }


def build_report_markdown(results: list[dict], page_count: int) -> str:
    lines = [
        "# Resume Skill Analysis & Career Report",
        f"- **Pages Analyzed:** {page_count}",
        "",
    ]
    for item in results:
        lines.append(f"## {item['role']} — {item['score']}% Match ({item['readiness']})")
        lines.append(f"- **Matched Skills:** {', '.join(item['matched']) or 'None detected'}")
        lines.append(f"- **Missing Skills:** {', '.join(item['missing']) or 'All listed skills found!'}")
        lines.append(f"- **Priority Skills to Learn First:** {', '.join(item['priority_skills']) or 'None'}")
        lines.append(f"- **Next Steps:** {item['roadmap']}")
        for proj in item["projects"]:
            lines.append(f"  - Project idea: {proj}")
        lines.append("")
    return "\n".join(lines)


def build_report_html(results: list[dict], page_count: int) -> str:
    cards = []
    for item in results:
        matched_str = escape(", ".join(item["matched"]) if item["matched"] else "None detected")
        missing_str = escape(", ".join(item["missing"]) if item["missing"] else "All listed skills found!")
        roadmap_str = escape(item["roadmap"])
        projects_html = "".join(f"<li>{escape(p)}</li>" for p in item["projects"])
        cards.append(
            f'<div style="border:1px solid #d0d7de;border-radius:10px;padding:16px;margin-bottom:16px;">'
            f'<h2>{escape(item["role"])} — {item["score"]}% ({escape(item["readiness"])})</h2>'
            f'<p><strong>Matched Skills:</strong> {matched_str}</p>'
            f'<p><strong>Missing Skills:</strong> {missing_str}</p>'
            f'<p><strong>Roadmap:</strong> {roadmap_str}</p>'
            f'<ul>{projects_html}</ul></div>'
        )
    return (
        f'<!DOCTYPE html><html><head><meta charset="utf-8"><title>Career Report</title></head>'
        f'<body style="font-family:Arial,sans-serif;max-width:820px;margin:32px auto;padding:0 16px;">'
        f'<h1>Resume Skill Analysis &amp; Career Report</h1>'
        f'<p>Pages Analyzed: {page_count}</p>{"".join(cards)}</body></html>'
    )
