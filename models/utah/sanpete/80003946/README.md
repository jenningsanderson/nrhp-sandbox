---
nrhp_ref: '80003946'
name: Hjort, Niels P., House
state: utah
county: sanpete
city: Fairview
address: N. Main St.
gers_id: f00a0d3a-412f-4141-966e-1896c945293b
overture_version: 5
status: finished
held_reason: null
identity_held: false
lon: -111.4395515
lat: 39.627729
eave_height_m: 4.4
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003946.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003946.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003946
anchor:
  lon: -111.4395515
  lat: 39.627729
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000001efd2fd722dc5bc0bf60376c5bd043401efd2fd722dc5bc0745fce6c57d0434013b70a6220dc5bc0745fce6c57d0434013b70a6220dc5bc0bf60376c5bd043401efd2fd722dc5bc0bf60376c5bd04340
  bbox:
  - -111.4396265
  - 39.627668
  - -111.4394765
  - 39.62779
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: fffc8151-6e5d-4f01-9f21-8fcba989f479
  judge_agent: 5b4fd159-f070-470e-8ac8-f5df4538c472
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80003946 — Hjort, Niels P., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

1.5-story oolite limestone modified temple-form: gable-facade two-room-deep central massing four front windows 2/2, 1.5-story side wing with three-opening facade + hipped porch classical columns, lean-to rear of wing, dormer on wing, internal chimney + wing fireplace. Photos p.1 viewed (stone gable + wing porch).

## Match decision

Score 39.8, dist 0.2 m, 173 m2, margin 17.7; accepted. Trace 12.9x13.5 m fits T plan.
Anchor = footprint ring vertex-mean (-111.4395515, 39.627729),
never the NRHP point [-111.43954938099995, 39.62766591800005]. Footprint 173.4 m2,
dist 0.2 m, score 39.8, sources ['Esri Community Maps', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche UT-14: chosen GERS
used by this model only (asserted in tranche result).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: wall texture + baseColorFactor, dark-glass accent,
   trim bands, brackets/columns/chimneys as documented; lettering not modelled.

Heights: eave 4.4 m, total 7.2 m. Eave 4.4 m, gable ridge 7.2 m.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO text/photos
sufficient or labelled inference where PDFs not digitized).

## Judge reviews

# Judge — 80003946 (UT-14, independent, stage-4 gate)

Independent judge; did not sculpt this model. Rendered candidate.gltf with pipeline/render_gltf_png.py plus extra azimuths (az45/135/225/315 where rendered, otherwise az45/225 opposite pair covering west/north facades), palette checked from glTF materials, compared vs cache-ut14 nomination photos (where digitized) and Section 7 / README evidence. Candidate = rounds/stage-3.gltf (hash-verified).

Final scores: 4/4/3/4/4 = 3.80
Verdict: PASS
Largest discrepancy: Oolite modified temple-form with side wing, hipped classical porch and dormer reads well; four front windows and lean-to are faint.
footprintProblem: none
Fix instructions: Regularize 2/2 front windows, wing three-opening facade, internal/wing chimneys.
Regression check: candidate is stage-3 unchanged; no massing/opening regression vs stage-2 evident — openings are regular bays in geometry (bowtie shards in painter renders are a centroid-sort artifact, not irregular window geometry); silhouette detail checked against photo/Section 7 as above. Identity-held: no.
