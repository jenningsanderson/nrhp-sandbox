---
nrhp_ref: 82003209
name: St. Charles-Muller's Hotel
state: nevada
county: carson_city
city: Carson City
address: 302-304-310 S. Carson St.
gers_id: 6e9d482d-6107-403e-ab5c-cec7fad0a547
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -119.76731333333333
lat: 39.16247605
eave_height_m: 11.0
total_height_m: 11.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003209.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003209.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003209
anchor:
  lon: -119.76731333333333
  lat: 39.16247605
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000059ada7b118f15dc0515b34aec9944340d00eb8ae18f15dc0deef0687cd9443405182a3891cf15dc085ecbc8dcd9443401be20e8a1cf15dc0628ca3cdcc9443400327dbc01df15dc08b0b51cfcc944340c1655fc31df15dc0b7966eb7c994434059ada7b118f15dc0515b34aec9944340
  bbox:
  - -119.7674416
  - 39.1624048
  - -119.7671315
  - 39.162523
publishable: false
footprint_problem: one-of-several
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: c9a7ad8e-e6b2-4627-b8f6-34aea759fed4
  judge_agent: 9c3c5c5a-2683-4053-b497-26cedc4ba7f1
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82003209 — St. Charles-Muller's Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3/5.gltf`; stage-5 = candidate, pending
independent re-judge (stage-4 was the judge gate on stage-3, no model).

## Evidence

St. Charles-Muller's Hotel, 302-310 S Carson. NPS Text Section 7 + Photos viewed. Two adjoining brick hotels: S Muller's (306-310) two-story, four segmental-arch street openings, five segmental-arch 2nd windows, flat roof false parapet; N St. Charles (302-304) three-story rectangular brick, 34x80 ft lot, E elevation four openings (two recessed doorways, two fixed windows, granite base), four 2nd + four 3rd windows large wooden lintels angled as pediments, N elevation smaller 6/6 sash same lintels. Porches/cornices removed.

## Match decision

REASSIGNED to named 6e9d482d 'St Charles Historic Hotel' (332 m2, N section) by name convergence; top 78a989dd (295 m2, score 34.8, 5.2 m) is the S Muller's section fragment and 75733480 the middle fragment - complex fragmented into three footprints, model is N St. Charles section only, Muller's flagged not modelled. Duplicate/fragment flag.
Anchor = footprint ring vertex-mean (-119.76731333333333, 39.16247605),
never the NRHP point [-119.76712425199997, 39.16199293900007]. Footprint 332.3 m2,
dist 45.7 m, score 13.8, sources ['OpenStreetMap'],
name 'St Charles Historic Hotel, Carson City NV'. Duplicate-GERS check within tranche: chosen GERS used by this model only.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

4. Judge gate (stage-3): HELD, see JUDGE.md.
5. Stage-5 fix: Explicitly partial: chosen GERS is N St Charles fragment only (S Muller's is a separate footprint fragment, not in this GERS, still not modelled and flagged). St Charles block now fills footprint L: E front 4 ground (2 doors+2 fixed, granite base) + 4 + 4 with angled lintel-pediments, long N 6/6 elevation with lintels, lower W rear addition.

Heights: eave 11.0 m, total 11.8 m. Eave 11.0 m three stories / parapet 11.8 m photo proportion; no Overture height on named footprint.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Judge reviews

# Judge review — 82003209 St. Charles-Muller's Hotel

Independent judge (did not sculpt this model). Compared candidate.gltf render
(pipeline/render_gltf_png.py) and sculpt palette/dimensions against README
evidence, nomination Section 7 text and nomination photos in the
nevada-2026-12-30 cache-tranche2-2 cache (text-only/substitute-source where README so
states; NPS PDFs not digitized there), and tranche match data in README.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 3.5/2.5/2.5/3.5/2.5 = 2.90
Verdict: HELD
Largest discrepancy: Only N St Charles section modelled; S Muller's two-story section absent, and E 4+4+4 openings/lintel-pediments/cornice are sparse vs postcard photo.
footprintProblem: one-of-several

## Assessment
Three-story brick flat-roof block correct for N section; complex fragmented into three footprints, chosen named 332 m2.

## Regression / detail checks
Stage-3 is first independently judged round. Window regularity: openings are
regular rectangles/arches in render except X-textured/sparse panels noted
above; no overlapping irregular bays. Silhouette checked vs Section 7/photos
(or substitute text): roof/tower/porch/chimney discrepancies are in Largest
discrepancy. Unseen elevations follow documented rhythm and remain inferred.

## Fix instructions
Model Muller's section or explicitly ship as partial with held flag; add full E/N bay rhythm, granite base and angled lintels.

## Stage-5 fix (fix agent, same-agent regression check — not a re-judge)
Explicitly partial: chosen GERS is N St Charles fragment only (S Muller's is a separate footprint fragment, not in this GERS, still not modelled and flagged). St Charles block now fills footprint L: E front 4 ground (2 doors+2 fixed, granite base) + 4 + 4 with angled lintel-pediments, long N 6/6 elevation with lintels, lower W rear addition.
Regression/detail check vs stage-3 render: openings remain regular
rectangles/arches in documented bay rhythm, no overlapping irregular
windows added; silhouette features checked against Section 7/photos
above; complexity added only where judge fix instructions/evidence
call for it. Candidate = rounds/stage-5.gltf, pending independent
re-judge; no new scores claimed.

## Independent re-judge (stage-5) — 2026-12-30

Independent re-judge (did not sculpt, judge, or fix this model). Compared
rounds/stage-5.gltf render (pipeline/render_gltf_png.py; candidate.gltf
verified byte-identical to stage-5, stage-5 differs from stage-3) against
nomination photos and Section 7 evidence in cache-tranche2-2 and README
match data. Category order: massing/roof, openings/bays, features,
materials/color, footprint fit (0-5 each). Pass bar: mean>=3.5, no
category<3, footprint>=3.

Re-Judge scores: 3.5/3/3/3.5/2.5 = 3.10
Verdict: HELD
Largest discrepancy: Explicitly partial: only N St. Charles section modelled, S Muller's two-story section absent (separate footprint fragment); long N elevation remains sparse and a chimney floats on the flat roof.
footprintProblem: one-of-several

Assessment: Three-story brick flat-roof block with E 4+4+4 openings, angled lintel-pediments and granite base; complex fragmented into three footprints.
Regression/detail check: stage-5 vs stage-3 — openings remain regular
rectangles/arches in documented bay rhythm except X-textured glass panels
noted above; no new overlapping irregular bays; silhouette details
(chimneys/dormers/tower/porch) checked against Section 7/photos, with
discrepancies in Largest discrepancy. Unseen elevations remain inferred.
