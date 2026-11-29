# Daily position-tracker update (procedure)

Used by the daily scheduled task. Owner: Saeed Zohoorian. Today's date comes from the session.
The scheduled task cannot push to GitHub (it has no write access to this repo). The repository is
public and is only READ (clone it for the scripts). **All state lives in Google Drive.** Do not commit or push.

## Sources of truth
- Candidate facts: Google Drive `Saeed_Job_Search/Career_Files/MASTER_CV.md` (never invent skills, language levels or work authorisation).
- User-stated (2026-11-26, in chat): holds an Italian residence permit that allows work; eligible for the Dutch orientation-year (zoekjaar) permit as a Sapienza graduate.
- Priorities: countries Netherlands > Poland > Italy > others (Germany, Belgium, "Other Europe", ...). Types: entry-level jobs > internships > 1-2 year research programmes / traineeships > fully funded PhDs.
- Drive folder `Saeed_Job_Search/Position_Tracker` (id `17thzyhWGQX1EOT_dUNOA6lVm7jYzugbn`) holds:
  - `tracker_data.json`: THE tracker data (`rows`, `outreach`). Find the current copy by searching the folder for this title.
  - `Saeed_Position_Tracker.xlsx`: built from it.
  - `Saeed_Zohoorian_CV.pdf` (id `1pkVOWr_tPm0IHBfJ1nFKqbTCKelPTBJe`; also `cv/Saeed_Zohoorian_CV.pdf` in the repo).
- The Drive connector cannot replace file content: always upload a new file with `create_file`
  (disableConversionToGoogleType: true) and only after it succeeds `trash_file` the previous copy.

## Netherlands research focus (owner request, 2026-11-29)
Every run must also do a dedicated search for **Netherlands PhD, EngD and research positions** (research assistant,
junior researcher, research engineer, research internships at labs/institutes) and keep the sheet
`NL Research (PhD-EngD)` complete. Use row `type` values `PhD (funded)`, `EngD (2-yr, salaried)` or `Research position`
(country `Netherlands`) so they appear there. Sources: web search on academictransfer.com, werkenbij.uva.nl,
careers.tudelft.nl, jobs.tue.nl, utwente.nl, universiteitleiden.nl, uu.nl, ru.nl, rug.nl, vu.nl, maastrichtuniversity.nl,
JADS, 4TU EngD, CWI, TNO, ARCNL, NKI and UMCs; plus JobDataLake (`q` = "research assistant", "junior researcher",
"research engineer", "research intern"; leave seniority empty, because PhD listings have none). Mark rows whose deadline has passed as `CLOSED?`.
Put Netherlands research finds first in the summary, with their deadlines.

## Steps
1. Clone `https://github.com/saeedzns/Position-finder` (branch `claude/data-science-job-search-deqiqo`) read-only.
   Download the current `tracker_data.json` from the Drive folder into `tracker/tracker_data.json`.
2. Search for new postings (last 7 days):
   - JobDataLake with the owner's paid key: `python3 tracker/jdl.py <query> <countries> <seniority> 7d 50`.
     The key is a network secret on the cloud environment for api.jobdatalake.com, injected by the proxy; never ask for it or print it.
     Do NOT use the JobDataLake MCP connector (shared free key, 500/day). Budget: at most 30 calls per run.
     On 402 (out of credits) or 401, do not retry; continue with the other sources and say so in the summary.
   - Indeed `search_jobs` per country/keyword, and web search for PhDs, research programmes and traineeships.
   - Keywords: junior/graduate data scientist, data analyst, machine learning, AI engineer, computer vision, internship, traineeship, PhD.
3. Write the new rows to a JSON list (same keys as existing rows; honest one-line fit note; priority A/B/C) and run
   `python3 tracker/add_rows.py tracker/tracker_data.json new_rows.json` (it de-duplicates by URL and org+role+city).
   Also compare against the latest `Saeed_Job_Search/State/JOB_SEARCH_TRACKER_*.md`. Set status `CLOSED?` on rows whose deadline has passed.
4. `python3 tracker/build.py tracker/Saeed_Position_Tracker.xlsx tracker/tracker_data.json`.
5. Upload the new `tracker_data.json` and `Saeed_Position_Tracker.xlsx` to the Drive folder, then trash the previous copies.
6. New professors or companies with a **verified** public email: add to `outreach`, then create a Gmail draft (never send)
   with the CV PDF attached. If Gmail drafting fails, write the text to a dated `Cold_Email_Drafts_YYYY-MM-DD` file in the Drive folder.
7. Never apply, never send email, never change MASTER_CV.md. End with a summary: new rows per country, top 3 with links, new drafts, any source that failed.
