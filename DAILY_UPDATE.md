# Daily position-tracker update (procedure)

Used by the daily scheduled task. Owner: Saeed Zohoorian. Today's date comes from the session.

## Sources of truth
- Candidate facts: Google Drive `Saeed_Job_Search/Career_Files/MASTER_CV.md` (never invent skills, language levels or work authorisation).
- User-stated (2026-11-26, in chat): holds an Italian residence permit that allows work; eligible for the Dutch orientation-year (zoekjaar) permit as a Sapienza graduate.
- Priorities: countries Netherlands > Poland > Italy > others (Germany, Belgium, ...). Types: entry-level jobs > internships > 1-2 year research programmes / traineeships > fully funded PhDs.
- Tracker data: `tracker/data.py` (rows `R`, outreach `OUT`). Builder: `tracker/build.py`. Email text: `tracker/emails.py`.
- Drive output: folder `Saeed_Job_Search/Position_Tracker` (id `17thzyhWGQX1EOT_dUNOA6lVm7jYzugbn`), current Excel file: search the folder for `Saeed_Position_Tracker.xlsx` (id after the 2026-11-26 third run: `1j-Eqki9n0dbwmMuZjIo_6XEUS48Imsup`). The Drive connector cannot replace file content, so upload the new build with `create_file` into the folder, then `trash_file` the previous copy (only after the new upload succeeds). CV PDF id `1pkVOWr_tPm0IHBfJ1nFKqbTCKelPTBJe`.

## Steps
0. JobDataLake: use the owner's paid key through `python3 tracker/jdl.py <query> <countries> <seniority> 7d 50` (or `tracker.jdl.search`). The key is a network secret on the Default cloud environment for api.jobdatalake.com, injected by the proxy, so never ask for it or print it. Do NOT use the JobDataLake MCP connector (shared free key, 500/day). Budget: at most 30 calls per run, one credit each (per_page 50). If it returns a 402 (out of credits) or 401, do not retry: continue with Indeed and web search, and say so in the summary.
1. Search for new postings (last 7 days) with JobDataLake via `tracker/jdl.py`, Indeed (`search_jobs` per country/keyword) and web search (PhDs, research programmes, traineeships). Keywords: junior/graduate data scientist, data analyst, machine learning, AI engineer, computer vision, internship, traineeship, PhD.
2. Deduplicate against `tracker/data.py` (same URL, or same org + role + city) and against the latest `Saeed_Job_Search/State/JOB_SEARCH_TRACKER_*.md`.
3. Append new rows with `add(...)` (first_seen = today), priority A/B/C with an honest one-line fit note. Change status to `CLOSED?` for rows whose deadline has passed.
4. Run `python3 tracker/build.py tracker/Saeed_Position_Tracker.xlsx` upload it with `create_file` (disableConversionToGoogleType: true) into the Position_Tracker folder, then trash the previous `Saeed_Position_Tracker.xlsx`.
5. New professors or companies with a **verified** public email: add to `OUT`, then create a Gmail draft (never send) with the CV PDF attached. If Gmail drafting fails, append the text to a dated `Cold_Email_Drafts_YYYY-MM-DD` doc in the Drive folder.
6. Commit and push to branch `claude/data-science-job-search-deqiqo`.
7. Never apply, never send email, never change MASTER_CV.md.
