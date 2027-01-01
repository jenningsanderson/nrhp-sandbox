---
nrhp_ref: 00001068
name: Centerfield School and Meetinghouse
state: utah
county: sanpete
city: Centerfield
address: 140 S. Main St.
gers_id: d7c067ea-9d50-49b6-b462-ac41dbc36243
overture_version: 2
status: finished
held_reason: null
identity_held: false
lon: -111.81981327999999
lat: 39.12361288
eave_height_m: 4.6
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00001068.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00001068.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00001068
anchor:
  lon: -111.81981327999999
  lat: 39.12361288
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000b79d110077f45bc0666b7d91d08f434041e6142e75f45bc0eff26382d08f4340a0ee4d1d75f45bc0e665039fd58f43408d4c762277f45bc0875dcaafd58f4340406a132777f45bc0ab0bd352d48f43406fb7c94d79f45bc04c039a63d48f4340aa73565579f45bc0065d0c2fd28f4340c741ae797af45bc06b984638d28f434003fe3a817af45bc0362f9809d08f4340ab7c2a0277f45bc0077de9edcf8f4340b79d110077f45bc0666b7d91d08f4340
  bbox:
  - -111.8199771
  - 39.123533
  - -111.8196481
  - 39.1237087
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: fffc8151-6e5d-4f01-9f21-8fcba989f479
  judge_agent: 5b4fd159-f070-470e-8ac8-f5df4538c472
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 00001068 — Centerfield School and Meetinghouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

One-story oolitic limestone T-plan school/meetinghouse facing east to Main St; 1897 east wing with concave mansard (Second Empire), symmetrical five-bay east facade, arched windows/central double door, wide cornice, gablet over door, two bays on N/S sides of east wing; older west stem with steep E-W gable, three openings each N/S side, brick chimney at west end. Photos p.1 viewed (east front, mansard + gablet).

## Match decision

Score 39.9, dist 0.1 m, 398 m2, margin 15.4 over City Hall candidate; accepted. T-plan trace 28.4x19.4 m; model volumes inset to documented T, not filling trace corners.
Anchor = footprint ring vertex-mean (-111.81981327999999, 39.12361288),
never the NRHP point [-111.81967406099994, 39.12370781900006]. Footprint 398.3 m2,
dist 0.1 m, score 39.9, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name The Old Rock Church. Duplicate-GERS check within tranche UT-14: chosen GERS
used by this model only (asserted in tranche result).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: wall texture + baseColorFactor, dark-glass accent,
   trim bands, brackets/columns/chimneys as documented; lettering not modelled.

Heights: eave 4.6 m, total 7.2 m. Eave 4.6 m one-story walls; mansard top 7.2 m from photo proportion vs trace width.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO text/photos
sufficient or labelled inference where PDFs not digitized).

## Judge reviews

# Judge — 00001068 (UT-14, independent, stage-4 gate)

Independent judge; did not sculpt this model. Rendered candidate.gltf with pipeline/render_gltf_png.py plus extra azimuths (az45/135/225/315 where rendered, otherwise az45/225 opposite pair covering west/north facades), palette checked from glTF materials, compared vs cache-ut14 nomination photos (where digitized) and Section 7 / README evidence. Candidate = rounds/stage-3.gltf (hash-verified).

Final scores: 4/4/3/4/3 = 3.60
Verdict: PASS
Largest discrepancy: East mansard reads as a plain hipped roof; concave Second Empire profile and gablet over central door are weak vs photo/Section 7, though T-plan, five-bay arched east facade and west gable stem are right.
footprintProblem: none
Fix instructions: Steepen/lower-break the mansard into a concave two-pitch profile, enlarge gablet and wide cornice; keep T volumes inset in 398 m2 trace.
Regression check: candidate is stage-3 unchanged; no massing/opening regression vs stage-2 evident — openings are regular bays in geometry (bowtie shards in painter renders are a centroid-sort artifact, not irregular window geometry); silhouette detail checked against photo/Section 7 as above. Identity-held: no.
