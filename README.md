# Position-finder

Daily job, internship, research-programme and PhD tracker for Saeed Zohoorian.

- `tracker/tracker_data.json`: snapshot of the tracker data (the live copy is in Google Drive, updated daily)
- `tracker/add_rows.py`: adds new rows with de-duplication
- `tracker/jdl.py`: JobDataLake search with the owner key (proxy-injected)
- `tracker/build.py`: builds `Saeed_Position_Tracker.xlsx` (one sheet per country, plus Europe-wide programmes and Cold outreach)
- `tracker/emails.py`: cold-email templates
- `cv/build_cv.py`: general AI/ML CV PDF (from the vetted AI_ML_DATA_SCIENCE baseline)
- `DAILY_UPDATE.md`: the daily update procedure
