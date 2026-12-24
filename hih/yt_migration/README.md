# YouTube migration: old channel → @thehomeimprovementhub101

- New channel: UCqWTDJhqWwhEL703Noc15Sw (all 79 videos uploaded as private drafts from Google Takeout).
- `plan.json` is the single source of truth: one entry per draft in publish order, with final title, description, tags,
  publishAt (UTC) and status (`pending` → `scheduled`).
- Schedule: 3 a day, 9:00 / 12:00 / 18:00 US Eastern (14:00 / 17:00 / 23:00 UTC); 1 long + 2 Shorts while long videos last.
- Apply an entry: vidIQ `vidiq_update_video` (privacyStatus private + publishAt; 5 credits each) or YouTube Studio
  in the browser (free). Then set its status to `scheduled` and commit.
- Rebuild: `python3 build_metadata.py 2026-12-25` (overwrites statuses; only before anything is scheduled).
