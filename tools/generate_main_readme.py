"""Builds the README shown on the `main` branch (README_MAIN.md) from egodata.csv:
recent surveys and the papers of the last two years grouped by venue, with a link
to the full index on GitHub Pages. Run from inside tools/, then copy README_MAIN.md
to README.md on the main branch.
"""
import datetime

import pandas as pd

from read_cvs_generate_readme import add_git_command, strip_dataframe

SITE = "https://egocentricvision.github.io/EgocentricVision/"
VENUE_ORDER = ["ECCV", "CVPR", "ICCV", "NeurIPS", "ICLR", "WACV"]


def year_of(value):
    try:
        return int(float(value))
    except (TypeError, ValueError):
        return None


def unique_lines(rows):
    seen, lines = set(), []
    for _, row in rows.iterrows():
        if row["Title"] in seen:
            continue
        seen.add(row["Title"])
        lines.append(row["Git Command"])
    return lines


def main():
    df = strip_dataframe(pd.read_csv("egodata.csv"))
    df = add_git_command(df)
    df["_year"] = df["Year"].map(year_of)
    latest = int(df["_year"].max())
    years = [latest, latest - 1]

    papers = df[(df["Category"] == "Papers") & (df["_year"].isin(years))].copy()
    papers["_venue"] = papers["Conference"].fillna("").astype(str).str.strip()

    groups = []
    for year in years:
        for venue in VENUE_ORDER:
            rows = papers[(papers["_year"] == year) & (papers["_venue"] == venue)]
            if len(rows):
                groups.append((f"{venue} {year}", unique_lines(rows)))
    others = papers[~papers["_venue"].isin(VENUE_ORDER)].sort_values("_year", ascending=False)
    if len(others):
        groups.append((f"Other venues ({years[1]}-{years[0]})", unique_lines(others)))

    surveys = df[(df["Category"] == "Surveys") & (df["_year"].isin(years))].sort_values("_year", ascending=False)

    out = []
    out.append(f"# [Egocentric Vision]({SITE})")
    out.append("")
    out.append(f"> 🖥️ For a better reading experience, visit: {SITE}")
    out.append("")
    out.append("---")
    out.append("")
    out.append("## 📜 Recent Papers from Top Conferences — " + " · ".join(name for name, _ in groups if not name.startswith("Other")))
    out.append("")
    out.append("A curated collection of the most relevant and impactful papers on **Egocentric Vision** from the top computer vision conferences.")
    out.append("")
    out.append("We do our best to keep this list complete and up to date. If you notice a missing paper, feel free to reach out — we'd be happy to add it! 🙏")
    out.append("")
    out.append(f"> 📚 Looking for papers from previous years, datasets, challenges and devices? Browse the full archive here → {SITE}")
    out.append("")
    out.append("---")
    out.append("")
    out.append("**Last update:** " + datetime.date.today().strftime("%B %Y"))
    out.append("")
    out.append("- " + "\n- ".join(f"[{name}](#{name.lower().replace(' ', '-').replace('(', '').replace(')', '')})" for name, _ in [("Surveys", None)] + groups))
    out.append("")
    out.append("## Surveys")
    out.append("")
    for line in unique_lines(surveys):
        out.append(line)
        out.append("")
    for name, lines in groups:
        out.append(f"## {name}")
        out.append("")
        for line in lines:
            out.append(line)
            out.append("")
    out.append(f"Datasets, challenges and devices are listed on the full page: {SITE}")
    out.append("")

    with open("README_MAIN.md", "w", encoding="utf-8") as f:
        f.write("\n".join(out))
    print("README_MAIN.md written:", sum(len(lines) for _, lines in groups), "papers in", len(groups), "groups")


if __name__ == "__main__":
    main()
