---
nrhp_ref: 524834
name: St. Christopher's Episcopal Mission
state: utah
county: san_juan
city: Bluff
address: UT 163
gers_id: 6aa52e4c-9a50-4e13-a658-aadd83114b82
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
lon: -109.51424285
lat: 37.2849906
eave_height_m: 3.2
total_height_m: 4.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02001042.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02001042.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02001042
anchor:
  lon: -109.51424285
  lat: 37.2849906
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000082e3326eea605bc069b812cb77a44240e2f1a3d0e8605bc0b727486c77a4424054967c47e8605bc072f2c7597da44240f3870be5e9605bc0258392b87da4424082e3326eea605bc069b812cb77a44240
  bbox:
  - -109.5143085
  - 37.2848945
  - -109.5141772
  - 37.2850867
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: 678a6a9d-569a-48e5-a473-70a70c1deafe
  judge_agent: 38805ed5-bc6d-47e9-9800-c95b60d1d4ee
  fix_agent: 8a80a4c9-6ec0-43cc-8ca9-2aa3eb281aa2
  rejudge_agent: cd4e495f-592a-492c-8e68-32c231fed3df
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 02001042 — St. Christopher's Episcopal Mission

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

St. Christopher's Mission complex (1943-51), UT-163 east of Bluff: 3 contributing + 8 noncontributing buildings; coursed-rubble sandstone, vernacular Mission style, arched courtyard entryways, multi-light wood casements, shallow-pitched shed roofs (Section 7); Photos pp.1-4 clinic elevations viewed. Modelled building is the long stone block at the NRHP point; rest of complex not modelled.

## Match decision

Top candidate 6aa52e4c score 34.4, 5.6 m, 178 m2, margin 34.4 over next; complex identity held — which contributing building the trace is (clinic/mission-house wing) is not proven, anchor unverified.
Anchor = footprint ring vertex-mean (-109.51424285, 37.2849906), never the NRHP
point [-109.51434359699999, 37.284994751000056]. Footprint 178.2 m2, dist 5.6 m,
score 34.4, sources ['OpenStreetMap'], name None.
Duplicate-GERS check within tranche UT-7: chosen GERS used by this model only in tranche UT-7 (checked across all 27 building records; district/structure candidates not sculpted).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches per Section 7 and photos.
3. Materials/refinement: stucco wall texture, trim bands,
   columns/chimneys/dormers as documented; lettering not modelled.

Heights: eave 3.2 m, total 4.1 m, from Section 7/photo proportion and
footprint scale. Gaps/inference are labelled in the sculpt.py docstring;
unseen elevations follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix

coursed-rubble stone texture (was stucco), regular 6-bay multi-light casement rhythm on both long elevations + 2 per end, tall arched courtyard entries front/back with steps replacing plain door. Clinic vs mission-house identity still unproven (complex plan check owed) — footprint/GERS/anchor unchanged.

## Judge reviews

# Judge — 02001042 (UT-7, san_juan)

Independent judge (did not sculpt this model). Candidate rendered with
`pipeline/render_gltf_png.py` and compared against cache-ut7 nomination
Text/Photos evidence and the building README. Rubric: A massing/roof,
B openings/bays, C features, D materials/color, E footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

Final scores: 3/2/2/2.5/2.5 = 2.40
Verdict: HELD
footprintProblem: unsure-match

Largest discrepancy: No arched courtyard entries or multi-light casement rhythm; plain long shed block does not identify which contributing mission building it is.

Fix instructions: Add arched entries and regular multi-light casements, coursed-rubble sandstone texture (not stucco), and verify clinic vs mission-house identity against complex plan before re-judge.

## Re-judge (stage 5)

Re-judge scores: 3/3/3/3.5/2.5 = 3.00
Verdict: HELD
Largest discrepancy: Identity unproven: cache evidence does not prove whether this long stone block is the clinic or a mission-house wing of the 3-contributing-building complex; arched entries/casements now present but generic.
footprintProblem: unsure-match
Regression check: Windows regular 6-bay; no floating features seen; shed roof shallow as documented; roof render shows pale triangular patches/holes and silhouette is a plain long block.
Justification: Independent re-judge (did not sculpt/judge/fix); rendered candidate.gltf with pipeline/render_gltf_png.py, compared with cache-ut7 nomination photos/Section 7 via README evidence, and checked sculpt.py palette/texture (renderer may not show wall texture). Stone texture/palette in sculpt.py now coursed-rubble (renderer does not show texture); massing/openings/features adequate, but identity-unproven models stay HELD and footprint fit <3.
