---
nrhp_ref: 80003941
name: Goulding's Trading Post
state: utah
county: san_juan
city: Gouldings
address: Off UT 47
gers_id: 755c33bc-b652-4ee7-a64c-2d9f09ee9660
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
lon: -110.20346380000001
lat: 37.006574275
eave_height_m: 6.4
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003941.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003941.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003941
anchor:
  lon: -110.20346380000001
  lat: 37.006574275
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000028b5bc17048d5bc056a5e320d7804240f139668f068d5bc0f01bba34d9804240a9e628f6068d5bc0c1cb67d4d7804240bc15d396048d5bc05db00a8ad580424028b5bc17048d5bc056a5e320d7804240
  bbox:
  - -110.2035499
  - 37.0065167
  - -110.2033748
  - 37.0066286
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: 678a6a9d-569a-48e5-a473-70a70c1deafe
  judge_agent: 38805ed5-bc6d-47e9-9800-c95b60d1d4ee
  fix_agent: 8a80a4c9-6ec0-43cc-8ca9-2aa3eb281aa2
  rejudge_agent: cd4e495f-592a-492c-8e68-32c231fed3df
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80003941 — Goulding's Trading Post

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Goulding's Trading Post (1924): two-story flat-roofed locally quarried coursed sandstone block, porch most of front width open on top/enclosed below, smaller 1923 gable-roofed stone storage building behind not modelled; 1960s motel complex excluded (Section 7; Photos pp.1-4 viewed).

## Match decision

Nearest 755c33bc 84 m2 at 16.1 m (<=25 m convergence, assumptive); named Goulding's Lodge traces (751/1312 m2, 115+ m) rejected as motel complex. Identity held, anchor unverified.
Anchor = footprint ring vertex-mean (-110.20346380000001, 37.006574275), never the NRHP
point [-110.20323728799997, 37.00661422400003]. Footprint 83.6 m2, dist 16.1 m,
score 23.9, sources ['OpenStreetMap'], name None.
Duplicate-GERS check within tranche UT-7: chosen GERS used by this model only in tranche UT-7 (checked across all 27 building records; district/structure candidates not sculpted).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches per Section 7 and photos.
3. Materials/refinement: stucco wall texture, trim bands,
   columns/chimneys/dormers as documented; lettering not modelled.

Heights: eave 6.4 m, total 7.6 m, from Section 7/photo proportion and
footprint scale. Gaps/inference are labelled in the sculpt.py docstring;
unseen elevations follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix

coursed sandstone texture, spurious chimney removed, porch rebuilt enclosed-below/open-balcony-above with railings and balcony door, regular 4-bay upper front openings, thinner flat parapet. Trace identity (1924 post vs storage/motel) still unproven.

## Judge reviews

# Judge — 80003941 (UT-7, san_juan)

Independent judge (did not sculpt this model). Candidate rendered with
`pipeline/render_gltf_png.py` and compared against cache-ut7 nomination
Text/Photos evidence and the building README. Rubric: A massing/roof,
B openings/bays, C features, D materials/color, E footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

Final scores: 3.5/2.5/3/2.5/2.5 = 2.80
Verdict: HELD
footprintProblem: unsure-match

Largest discrepancy: Two-story flat stone block + porch present but openings sparse, coursed sandstone replaced by stucco, and 84 m2 assumptive trace 16 m from point is unproven.

Fix instructions: Confirm trace is the 1924 post (not storage/motel), add porch open-top/enclosed-below reading, regular front openings, coursed sandstone texture; remove/justify chimney.

## Re-judge (stage 5)

Re-judge scores: 3/3/3.5/3.5/2.5 = 3.10
Verdict: HELD
Largest discrepancy: Identity unproven: 84 m2 assumptive trace 16.1 m from point not proven in cache to be 1924 post vs storage/motel; roof slab reads sloped.
footprintProblem: unsure-match
Regression check: 4-bay upper openings regular; balcony/railings grounded, no floating features; flat roof should read flatter; porch silhouette present.
Justification: Independent re-judge (did not sculpt/judge/fix); rendered candidate.gltf with pipeline/render_gltf_png.py, compared with cache-ut7 nomination photos/Section 7 via README evidence, and checked sculpt.py palette/texture (renderer may not show wall texture). Coursed sandstone texture, enclosed-below/open-above porch and regular bays improved, but identity-unproven stays HELD.
