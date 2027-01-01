---
nrhp_ref: 78002660
name: Bryce Canyon Airport
state: utah
county: garfield
city: Panguitch
address: SE of Panguitch off UT 12
gers_id: 97bdf819-87f2-4bd3-9470-115d9cfaaa6d
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
lon: -112.15529394
lat: 37.70127782
eave_height_m: 5.4
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002660.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002660.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002660
anchor:
  lon: -112.15529394
  lat: 37.70127782
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000006000000adb6ac0cf4095cc05b4af14cc3d942406786e86bf1095cc010632d99bed94240c0fffbf8f0095cc086938f38bfd9424046949b4dec095cc024cf9ac4c5d942405624cbeeee095cc06fb65e78cad94240adb6ac0cf4095cc05b4af14cc3d94240
  bbox:
  - -112.1555206
  - 37.7011291
  - -112.1550478
  - 37.7014914
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: 678a6a9d-569a-48e5-a473-70a70c1deafe
  judge_agent: 38805ed5-bc6d-47e9-9800-c95b60d1d4ee
  fix_agent: 8a80a4c9-6ec0-43cc-8ca9-2aa3eb281aa2
  rejudge_agent: cd4e495f-592a-492c-8e68-32c231fed3df
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78002660 — Bryce Canyon Airport

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Bryce Canyon Airport Hangar (1936-37 WPA): sawed-log barn-shaped hangar, main portion approx. 65x45 ft excluding sheds, south shed offices/waiting room, north shed overhang, gabled corrugated-tin roof, half-timbered front gable, continuous rows of 6-pane double-sash windows, large sliding front doors with multi-pane tops, white-painted wood (Section 7; Photos pp.1-4 viewed, front elevation p.2).

## Match decision

Nearest 97bdf819 778 m2 at 32.8 m rejected as full plan (trace = hangar+sheds+apron extent, far larger than documented 65x45 ft main + sheds); documented plan centred in trace, identity held, anchor unverified. Next candidates 336/119 m2 are adjacent airport buildings.
Anchor = footprint ring vertex-mean (-112.15529394, 37.70127782), never the NRHP
point [-112.15483966199997, 37.70113638600003]. Footprint 778.5 m2, dist 32.8 m,
score 7.2, sources ['OpenStreetMap'], name None.
Duplicate-GERS check within tranche UT-7: chosen GERS used by this model only in tranche UT-7 (checked across all 27 building records; district/structure candidates not sculpted).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches per Section 7 and photos.
3. Materials/refinement: clapboard wall texture, trim bands,
   columns/chimneys/dormers as documented; lettering not modelled.

Heights: eave 5.4 m, total 9.2 m, from Section 7/photo proportion and
footprint scale. Gaps/inference are labelled in the sculpt.py docstring;
unseen elevations follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix

modelled documented 65x45 ft main hangar centred in 778 m2 trace (apron/shed extent not filled), south office shed + north overhang, two large sliding front doors with multi-pane tops and rail, half-timbered front gable, continuous regular 6-pane window rows, white sawed-log walls, light corrugated gable roof.

## Judge reviews

# Judge — 78002660 (UT-7, garfield)

Independent judge (did not sculpt this model). Candidate rendered with
`pipeline/render_gltf_png.py` and compared against cache-ut7 nomination
Text/Photos evidence and the building README. Rubric: A massing/roof,
B openings/bays, C features, D materials/color, E footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

Final scores: 3/2/2/2.5/1.5 = 2.20
Verdict: HELD
footprintProblem: too-big

Largest discrepancy: 778 m2 trace is far larger than documented 65x45 ft main hangar plus sheds; large sliding multi-pane front doors and continuous 6-pane window rows missing.

Fix instructions: Model documented 65x45 ft plan centred in trace (do not fill apron/shed extent), add sliding front doors, half-timbered front gable, continuous 6-pane rows, white sawed-log walls, corrugated gable roof.

## Re-judge (stage 5)

Re-judge scores: 3.5/3/3.5/3/2 = 3.00
Verdict: HELD
Largest discrepancy: 778 m2 trace is hangar+sheds+apron extent, far larger than documented 65x45 ft main hangar; model centred in trace does not fit footprint.
footprintProblem: too-big
Regression check: Continuous 6-pane rows regular; sheds grounded; gable roof correct; sliding-door front not visible in render angle, silhouette barn-like.
Justification: Independent re-judge (did not sculpt/judge/fix); rendered candidate.gltf with pipeline/render_gltf_png.py, compared with cache-ut7 nomination photos/Section 7 via README evidence, and checked sculpt.py palette/texture (renderer may not show wall texture). Documented plan, sheds, half-timbered gable, white sawed-log palette/clapboard texture improved, but footprint fit 2 keeps HELD.
