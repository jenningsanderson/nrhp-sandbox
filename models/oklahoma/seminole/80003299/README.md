---
nrhp_ref: '80003299'
name: Brown, Jackson, House
state: oklahoma
county: seminole
city: Wewoka
address: 1200 S. Muskogee Pl.
gers_id: 400deb7c-9974-4866-8fec-588591e39b6f
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity_held: nearest 6.4m score 33.6; awaiting judge'
lon: -96.49039989
lat: 35.14820583
eave_height_m: 6.8
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003299.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003299.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003299
sculpt: sculpt.py
anchor:
  lon: -96.49039989
  lat: 35.14820583
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000003e35a847641f58c0e04735ecf7924140af946588631f58c08744ebf2f792414074d8d880631f58c09a739593f5924140ecfda1f4601f58c023298ea8f592414034db15fa601f58c0f9d1ba57f79241407554da87611f58c07c54b252f79241401b51908e611f58c09eae939ff9924140aa4df795621f58c0ce323097f99241409e2c1098621f58c0b0d1cd59fa924140d3c9085e631f58c009d51753fa924140dfeaef5b631f58c0f1aceea2f9924140bbb2b04c641f58c0b6f0619bf99241403e35a847641f58c0e04735ecf7924140
  bbox:
  - -96.490497
  - 35.148119
  - -96.490293
  - 35.148265
publishable: false
footprint_problem: wrong-building
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality
    noted, iteration continues; identity_held: nearest 6.4m score 33.6; awaiting judge'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80003299 — Brown, Jackson, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Two-story frame house, cross-gabled roof, two-tier front porch with spindlework/turned posts and railings, tall narrow windows, massive exterior stone chimney on side, stone foundation (photo). Cache: cache-ok4-5 (Text/Photos PDFs; not-digitized labelled where applicable).

## Match decision

Chosen GERS `400deb7c-9974-4866-8fec-588591e39b6f` v4, score 33.6, dist 6.4 m,
area 201.2 m², sources Microsoft ML Buildings, evidence ['dist 6.4m'].
identity_held: nearest 6.4m score 33.6; awaiting judge. Anchor = footprint ring vertex-mean (-96.49039989, 35.14820583), never the NRHP point [-96.49044042299994, 35.148061539000025].

## Model / stages / palette / heights

1. Massing: footprint-rooted 16.3×12.4 m block on footprint PCA axes (u at -31.1°,
   bbox scaled to footprint area), gable_u roof, 2 storey(s).
2. Openings: 4 front bays, 4 side bays per floor per evidence/photo rhythm.
3. Features/materials: documented features in sculpt.py stage-3 section; wall/roof/accent
   palette from evidence; lettering not modelled.

Heights eave 6.8 m / total 9.0 m from documented storeys and photo proportion.
Gaps/inference flagged in held_reason and evidence above; unseen elevations follow
documented rhythm. Mapillary not used.

## Stage 5 fix

5. Fix (stage-5, `rounds/stage-5.gltf` = candidate): two-tier porch spindlework (denser rails) + turned posts + massive stone chimney (widened, capped) strengthened. Identity_held unchanged. Regression check vs stage-3: no added complexity without documented/judge-cited evidence; regular windows/silhouette unchanged except as noted. Re-judge pending (separate agent).

## Judge reviews

# Judge — 80003299 Brown, Jackson, House
Independent judge (separate from sculptor, wave4). Evidence: cache-ok4-5 nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 4/3/3/3/2 = 3.0
Verdict: HELD
Largest discrepancy: identity_held nearest (score 33.6, 6.4m); two-tier porch spindlework/turned posts/railings and massive stone chimney simplified
footprintProblem: wrong-building
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Two-story frame cross-gabled house with two-tier porch, tall narrow windows, stone chimney/foundation matches photo form. Identity risk dominates.
Regression/detail check: Windows regular tall, chimney present, porch tiers present, no spurious dormers/spire.

## Re-judge (stage-5 fix, separate judge)
Final scores: 4/3/3.5/3.5/2 = 3.20
Verdict: HELD
Largest discrepancy: identity_held nearest (score 33.6, 6.4m); two-tier porch spindlework/turned posts/railings and massive stone chimney simplified
footprintProblem: wrong-building
Re-judge (separate, brief): stage-5 candidate verified byte-identical to rounds/stage-5.gltf and different from stage-3; scored massing/openings/features/materials/footprint vs initial judge evidence/critique and README/sculpt.py stage-5 fix (two-tier porch spindlework (denser rails) + turned posts + massive stone chimney (widened, capped) strengthened). Footprint/identity unchanged by the fix, so footprint score held. Regression vs stage-3: targeted documented additions only per README/sculpt.py, no new undocumented massing/silhouette claimed.
