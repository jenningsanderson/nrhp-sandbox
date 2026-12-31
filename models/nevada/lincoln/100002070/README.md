---
nrhp_ref: 100002070
name: Pioche Firehouse
state: nevada
county: Lincoln
city: Pioche
address: Lots 3 & 32, Block 1 of Pioche Townsite, N of Main St. & Lacour
gers_id: d9c033df-c78b-48f4-9a80-2c3fbc127bab
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.45159215
lat: 37.93018845
eave_height_m: 4.2
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100002070.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100002070.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100002070
sculpt: sculpt.py
anchor:
  lon: -114.45159215
  lat: 37.93018845
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000002b099ae0e59c5cc00f8a9c7411f74240a74fbc14e89c5cc0f22e72aa10f7424083a7ebe4e79c5cc0e053ef5f0ff742400861c9b0e59c5cc0feae192a10f742402b099ae0e59c5cc00f8a9c7411f74240
  bbox:
  - -114.4516651
  - 37.9301567
  - -114.4515192
  - 37.9302202
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 3.0
  - 3.5
  - 4.5
  footprint_fit: 4.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 142ff414-a065-4cab-9206-e12418447d98
  judge_agent: 4bdb5fc5-7ae3-437c-8d40-57edfab80816
  fix_agent: d15f8d65-91e0-4461-9faf-9f93106bc7d1
  rejudge_agent: 4c070f52-d1c6-4065-aa40-a82b9e03dbfe
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100002070 — Pioche Firehouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement; candidate, judged stage).
Status held awaiting independent judge; no quality score claimed.

## Evidence (Section 7 read; nomination photos viewed unless noted)

1928 one-part commercial block firehouse, wood dropboard facade (west, Lacour St), corrugated steel secondary elevations (dark, red-trim 6/6 window north), flat rolled-asphalt roof, bell tower NW corner pyramidal flared roof ~5 ft above facade with large red bell, pair of swinging carriage doors with 2x3 glazing + small panel door NW, sign board + beaded cornice over doors, board-formed concrete daylight basement east/south, brick chimney south. Text PDF embedded Photos 1-3 viewed.

Heights: Eave 4.2/tower 6.7 m: garage door + tower 5 ft above facade per nomination.

## Match decision

cand0 score 90 point-in-footprint, 54.4 m2, 12.2x4.6 m; u=13deg toward rear east, front -u, north +v. Narrow single-truck garage matches footprint.
Chosen candidate index 0: score 90.0, dist 0.0 m, area 54.4 m2,
name None, evidence ['point-in-footprint', 'dist 0.0m']. Anchor = footprint ring vertex-mean
(-114.45159215, 37.93018845), never the NRHP point [-114.451645139, 37.93017439500005].

## Stages

1. Massing: footprint-rooted volumes/roof forms per evidence.
2. Openings/features: doors/windows/bays per Section 7 + photos.
3. Refinement: bands/cornice/signage/steps/chimneys and palette; rendered
   check against nomination photo viewpoint where available.
5. Fix round (HELD 3.30, largest: uniform beige vs white facade/dark steel sides, red X carriage doors): white dropboard facade, dark corrugated-steel secondary elevations, legible paired carriage doors with dark glazing and red-framed panel door, sign board with lettering ticks and red beaded cornice, open bell tower with red bell, daylight basement E/S. Regression: plain panel doors, no X-bracing. Awaiting independent re-judge.

## Judge reviews

# Judge — 100002070 Pioche Firehouse

Independent judge (did not sculpt), Nevada tranche 1-1, 2026-12-30. Evidence: README, Section 7, nomination photos, candidate renders from two opposite corners.

Scores (massing/openings/features/materials/footprint, 0-5): 3.5/3/3/2.5/4.5
Final scores: 3.5/3/3/2.5/4.5 = 3.30
Verdict: HELD
Largest discrepancy: Beige uniform walls vs white dropboard facade + dark corrugated-steel sides; carriage doors/sign/bell read as red X panels
footprintProblem: none

Regression/detail: No earlier judged round to regress against; stage-3 candidate checked for opening regularity/bay rhythm and silhouette details (belfry/cupola/pediment/marquee/signage/chimneys/dormers as applicable). X-muntin/X-braced panels where present are a detail defect, not evidence-based complexity. Detail findings are in Largest discrepancy and Fixes.

Fixes: Dark steel secondary elevations, white/red-trim facade, legible paired carriage doors+panel door, sign board/beaded cornice, open bell tower with red bell, daylight basement.

## Re-Judge (independent, did not sculpt/judge/fix) — 2026-12-30
Evidence: Section 7, nomination photos, candidate (stage-5) renders from two opposite corners (z-buffer, texture-average wall colour), stage-3 renders for regression.
Re-Judge scores: 3/2.5/3/3.5/4.5 = 3.30
Verdict: HELD
Largest discrepancy: Daylight basement/window detached-floating on slope side and white facade carriage doors cramped/illegible; red side panel/chimney overdone
footprintProblem: none
Regression vs stage-3: white facade vs dark steel sides, open bell tower/red bell and sign/cornice improved, X doors removed; but basement detachment is a new defect and facade legibility regressed vs stage-3 red doors.
