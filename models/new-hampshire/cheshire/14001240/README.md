---
nrhp_ref: 14001240
name: Hutchinson House
state: new-hampshire
county: cheshire
city: Alstead
address: 400 Alstead Center Rd.
gers_id: a1639728-c33d-43a8-a8db-6191eaed2b94
overture_version: 4
status: held
lon: -72.32789762499999
lat: 43.122348175
eave_height_m: 6.3
total_height_m: 8.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/14001240.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/14001240.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/14001240
sculpt: sculpt.py
anchor:
  lon: -72.32789762499999
  lat: 43.122348175
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000007e10131efe1452c08154d4aaa78f45403282d778fa1452c051a2258fa78f45406e275b6efa1452c0f664598baa8f454084150214fe1452c0915731a6aa8f45407e10131efe1452c08154d4aaa78f4540
  bbox:
  - -72.3280101
  - 43.122301
  - -72.3277851
  - 43.1223953
publishable: false
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 14001240 — Hutchinson House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

1805-09 Georgian/Federal 2-story white clapboard, east 5-bay facade center 10-panel door, 12/12 sash with blinds, low hip roof, two brick chimneys, south 3+door/4, north 3/3, 1998 1-story kitchen ell at NW + 24ft garage west (garage outside footprint). Photos in Text PDF pp.41-42 viewed; Photos PDF not digitized.

## Match decision

ASSUMPTIVE identity_held: a1639728 180.3m2 dist34.9m score5.1, only candidate within 192m, E-W rectangle matching main+ell west of east facade/road; no name/address in footprint. Rejected distant candidates >192m.
Chosen GERS `a1639728-c33d-43a8-a8db-6191eaed2b94` v4, score 5.1, dist 34.9 m,
area 180.3 m², name None, sources ['Microsoft ML Buildings'].
Anchor = footprint ring vertex-mean (-72.32789762499999, 43.122348175), never the NRHP point
(-72.32815113499998, 43.12200621200003).

## Model / stages / heights

1. Massing: footprint-rooted main block/roof form per nomination (u at 0°).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: cornices/bands, chimneys, porch/columns/steps, cupola/tower as documented.

Heights eave 6.3 m / total 8.1 m from nomination form and
photo proportion. Unseen elevations follow the documented rhythm; gaps flagged
in match decision. Mapillary not used — NPS text/photos were sufficient
(Hutchinson photos are in its Text PDF; its Photos PDF is not digitized).

Stage 5 (fix, = candidate): identity still unproven (34.9m, score 5.1, only candidate) -- no geometry can verify it; garage-with-workshop-above modelled taller at west with garage door + workshop windows, 1-story kitchen ell between, unevidenced columned porch removed for flat door surround, documented front shutters added.

## Judge reviews

# Judge review — 14001240 Hutchinson House
Judge agent: separate judge (df83f92b-be6f-4e93-af26-228412b29af8)
Final scores: 4/4/3/4/2 = 3.40
Verdict: HELD
Largest discrepancy: Identity unproven: only candidate within 192m is 34.9m away with score 5.1 — verify this footprint is the Hutchinson House before shipping as matched.
footprintProblem: unsure-match
Model itself is sound: 2-story white clapboard 5-bay east facade, center door, low hip roof, two brick chimneys and west ell match Section 7/photos in the Text PDF.
Openings follow the documented 5/3-bay rhythm regularly; south door and ell windows are plausible.
1998 ell/garage-with-workshop-above is reduced to a 1-story gable ell, and a columned entry porch is added without clear evidence.
Footprint fit fails the bar on match evidence alone, despite good geometry.

## Re-judge after stage 5
Re-judge scores: 4/4/3/4/2 = 3.40
Verdict: HELD
Largest discrepancy: Identity still unproven (only candidate 34.9m away, score 5.1) — verify this footprint is the Hutchinson House; geometry cannot cure the match.
footprintProblem: unsure-match
No net improvement vs prior 3.40: taller garage-with-workshop, unevidenced columned porch removed and documented front shutters added, offset by garage errors — gable roof and single bay vs documented 24x24ft hipped roof with cupola and paired garage bays.
Kitchen ell also sits flush west rather than projecting north with its bank of four casements; main 5-bay hip-roof block and regular openings remain sound.
