---
nrhp_ref: 86002245
name: US Post Office--Lancaster Main
state: new-hampshire
county: coos
city: Lancaster
address: 120 Main St.
gers_id: 891ca510-c395-46ca-a9ad-b6615a4fec9f
overture_version: 2
status: held
lon: -71.577361
lat: 44.487322164
eave_height_m: 5.6
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002245.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002245.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002245
sculpt: sculpt.py
anchor:
  lon: -71.577361
  lat: 44.487322164
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f000000545d763ef2e451c06493fc885f3e4640545ada04f3e451c07b59c97d613e46402b68ffa8f2e451c0a4349bc7613e4640548b8862f2e451c0f84c9b16613e46409d121093f0e451c04512bd8c623e4640a2427573f1e451c0207821c2643e464047d4fa11f5e451c01badb4d6613e464018810c78f4e451c0ec2e5052603e46408337ff0af4e451c0f8c264aa603e4640ee4916e6f3e451c0dbf1704c603e4640292e7d9ef5e451c0ed629ae95e3e464047020d36f5e451c0f4250ae35d3e46409ba7df2af4e451c05e7aa0ba5e3e464012c4d4f1f3e451c0ca0281295e3e4640545d763ef2e451c06493fc885f3e4640
  bbox:
  - -71.5774914
  - 44.4872402
  - -71.5771835
  - 44.4874499
publishable: false
held_reason: 'below judge pass bar (mean 3.6, verdict HELD); ships with quality noted,
  iteration continues; identity_held (coos-1): assumptive 37.2m SW-corner candidate,
  no name/address confirmation, merged protrusions may include neighbouring building;
  verify footprint identity (JUDGE)'
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 3.6, verdict HELD); ships with quality
    noted, iteration continues; identity_held (coos-1): assumptive 37.2m SW-corner
    candidate, no name/address confirmation, merged protrusions may include neighbouring
    building; verify footprint identity (JUDGE)'
  sculptor_agent: 62cf5d5f-4370-4086-85ad-2a82b2210c73
  judge_agent: 666637e7-2c6d-45e4-990a-145782ca0a8a
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86002245 — US Post Office--Lancaster Main

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held (finalize sets); awaiting independent judge. No judge scores claimed.
Identity: assumptive identity_held (37.2m, SW-corner convergence, east candidate rejected).

## Evidence (Section 7 read; Photos PDF viewed)

1935 US Post Office Lancaster Main: 1-story starved-classicism/art-deco masonry, flat roof, common-bond brick on granite base/water table, granite window trim/string course/cornice, projecting center with 6 engaged fluted granite columns, 2 large multi-pane steel windows flanking entrance with sidelights, raised parapet over center, lamp standards, ramp left of front. Front photo viewed.

## Match decision

REJECT top fbd43995 dist34.2m east across Main St (SE corner). Chosen 891ca510 dist37.2m area238.3 west/southwest candidate = nomination boundary 'southwest corner of Main and School Streets', close to street, main block 20.2m along Main-St axis (29deg) matching photo facade width; irregular ML outline with merged protrusions flagged. 25-50m WITH corner/address convergence; assumptive identity_held.
Chosen GERS `891ca510-c395-46ca-a9ad-b6615a4fec9f` v2, score 2.8, dist 37.2 m,
area 238.3 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-71.577361000, 44.487322164), never the NRHP point
(-71.57682295399997, 44.48760156900005).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 29°,
   27.4×13.6 m frame), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, crosses/pinnacles as
   documented; lettering not modelled.

5. Fix round stage-5 (judge 3.40, SW wing possible merged neighbour / ramp missing): the flagged SW ML-outline wing is removed from the model — only the nomination post office (main block + projecting centre) is modelled inside the footprint, with the excluded outline portion noted here rather than silently built as part of the building; identity remains assumptive/held. Ramp left of front added with handrail, granite lintels/sills/jambs around the two large steel windows, granite frieze and base on the projecting centre, end-wall and rear windows with loading door, lamp-standard globes. Regression check: six engaged columns, raised parapet, roundels and flat roof retained.

Heights eave 5.6 m / total 6.4 m from nomination form and
photo proportion (see sculpt.py docstring). Unseen elevations follow the
documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 86002245 US Post Office--Lancaster Main
Judge agent: separate judge 666637e7-2c6d-45e4-990a-145782ca0a8a
Final scores: 3/4/4/4/2 = 3.40
Verdict: HELD
Largest discrepancy: SW wing is a flagged possible merged neighbour modelled as part of the post office; verify identity/footprint and remove or justify that wing.
footprintProblem: merged

Assumptive match: chosen SW-corner candidate at 37.2m over the east candidate, per nomination boundary text — identity held.
Projecting centre with six engaged granite columns, two large steel windows, entrance/sidelights and raised parapet match the front photo well.
Granite base/string course, flat roof, brick palette, lamp standards and steps are present; ramp left of front is missing.
Main block fits the facade width, but the extra SW block inflates the footprint and may be a neighbouring building.

## Re-judge after stage 5
Re-judge scores: 4/4/4/4/2 = 3.60
Verdict: HELD
Largest discrepancy: Identity still assumptive (37.2m SW-corner candidate, no name/address confirmation); verify footprint identity before pass.
footprintProblem: merged
Flagged SW wing removed so only the nomination post office (main block + projecting centre, six engaged columns, raised parapet, roundels) is modelled, with ramp/handrail, granite trim and lamp globes added; no regularity regression.
Geometry now matches the front photo well, but the excluded outline portion and assumptive match remain unresolved.
Improvement vs prior mean 3.40 (+0.20); mean passes but footprint fit 2 keeps it HELD.
