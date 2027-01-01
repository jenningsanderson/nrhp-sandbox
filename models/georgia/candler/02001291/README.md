---
nrhp_ref: 02001291
name: Candler County Jail
state: georgia
county: candler
city: Metter
address: 349 N. Rountree St.
gers_id: b056bc1b-fb79-42dd-9af5-6b35b2d214c3
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -82.06106635
lat: 32.40116445
eave_height_m: 7.2
total_height_m: 8.85
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02001291.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02001291.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02001291
sculpt: sculpt.py
anchor:
  lon: -82.06106635
  lat: 32.40116445
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000003c269c27e88354c044937a05583340404833164de78354c0cd1a61f6573340408add8838e78354c01331804b5b334040d66e6017ea8354c08ad7ab7e5b33404041c69228ea8354c0ea758bc0583340401ec8d523e88354c07f07509d583340403c269c27e88354c044937a0558334040
  bbox:
  - -82.0611669
  - 32.4011219
  - -82.0609876
  - 32.4012297
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 02001291 — Candler County Jail

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was judge gate, no geometry).
Status held: stage-3 judged 3/3/2/3/4 = 3.00 HELD (JUDGE.md, footprintProblem: none); stage-5 fix awaiting re-judge.

## Evidence

1916 two-story five-bay painted-brick Colonial Revival jail, flat roof, pedimented parapet on east front, single-story shed-roof front porch on four columns on brick piers, 6/6 sash, original front door with transom, north/south five bays, rear three bays + one-story SW addition, three string courses. Photos 1-2 viewed.

## Match decision

Chosen score 90 point-in-footprint, dist 0, area 162.3m2, margin 62.9. L-outline = main block less SW notch/addition.
Chosen GERS `b056bc1b-fb79-42dd-9af5-6b35b2d214c3` v4, score 90.0, dist 0.0 m,
area 162.3 m², Overture height 3.6369996070861816, sources ['Microsoft ML Buildings'].
Identity confidence: confident point-in-footprint.
Anchor = footprint ring vertex-mean (-82.06106635, 32.40116445), never the NRHP point [-82.06110664299996, 32.401180356000054].

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 87.7°), roof/tower/portico massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices/parapets, chimneys, porch/portico/steps, dormers/discs as documented; lettering not modelled.
5. Fix (judge largest): three string courses rebuilt as flush strips on actual L-plan walls only (no floating rails across notch), flat roof thinned, pedimented front parapet widened with coping and gable to 8.85 m, front transom added.

Heights eave/total per front matter from nomination form and photo proportion (see sculpt.py SPEC note). Gaps/inference: Colonial Revival trim simplified; SW addition massing as before.
Mapillary not used — NPS text/photos
were sufficient, or (courthouses) photos not digitized and labelled text-only.

## Judge reviews

# Judge review - 02001291 (Georgia j-ga12, independent judge, local only)

Scores: 3/3/2/3/4 = 3.00
Verdict: HELD
Largest discrepancy: pedimented front parapet is a mangled roof fragment and three string courses render as protruding floating rails
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Evidence: nomination Section 7 + photos in cache-ga12 (text-only where noted), candidate.gltf render, README match decision. Sculpt.py not edited by judge.

Two-story five-bay painted-brick mass, flat roof, shed front porch on columns/piers and 6/6 sash rhythm read in principle against Photos 1-2; north/south/rear bays and SW addition are attempted. Front door/transom, porch detail and Colonial Revival trim are weak, windows dark/irregular in render. Pale painted-brick palette plausible. Point-in-footprint L-outline (90.0, 162.3 m2) fits main block/addition.
Regression/detail check: Windows broadly regular despite dark marks; no signage invented, chimneys not a documented feature to add. Fix parapet and string-course geometry.

## Re-judge — rj-ga12 (separate agent, stage-5 candidate = stage-5.gltf, hash-verified)

Final scores: 3/2/3/3/4 = 3.0
Verdict: HELD
Largest discrepancy: Pedimented front parapet still reads as a layered roof fragment, windows render as bow-tie/diamond marks, and the five-bay front door/transom is obscured by the porch.
footprintProblem: none

Evidence: Re-read Section 7 in cache-ga12 (1916 two-story five-bay painted-brick Colonial Revival jail, flat roof, shed front porch on four columns/brick piers, pedimented front parapet, 6/6 sash, front door with transom, five-bay north/south, three-bay rear with SW one-story addition, three string courses) and viewed Photos 1-2. Fresh render /tmp/rj-ga12/02001291-cand.png viewed vs stage-3; candidate.gltf md5 matches rounds/stage-5.gltf.
Critique: Massing/roof 3 — two-story L-plan mass, flat roof, porch and SW addition read; parapet gable is layered/mangled. Openings/bays 2 — bays are coded on front/sides/rear but render dark, clipped and diamond-shaped; front rhythm does not read as five regular bays. Features 3 — string courses now follow actual L-plan walls, porch columns/piers, coping and transom present; Colonial Revival trim simplified. Materials/color 3 — pale painted-brick palette plausible. Footprint fit 4 — point-in-footprint L-outline (90.0, 162.3 m2) fits main block/addition.
Regression/detail check: String-course floating rails across the notch are removed, though strips still protrude on rear/side; no signage/chimneys invented. Next fix: clean pedimented parapet geometry and make 6/6 sash render as regular rectangles on all elevations.
