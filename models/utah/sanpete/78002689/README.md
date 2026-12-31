---
nrhp_ref: '78002689'
name: Peterson, Canute, House
state: utah
county: sanpete
city: Ephraim
address: 10 N. Main St.
gers_id: 431d67e0-4fe4-4e53-ae7a-4f4bd8af645f
overture_version: 1
status: finished
held_reason: null
identity_held: false
lon: -111.58633449999999
lat: 39.360061900000005
eave_height_m: 6.6
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002689.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002689.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002689
anchor:
  lon: -111.58633449999999
  lat: 39.360061900000005
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000bbf2599e87e55bc0d03f660c18ae4340bbf2599e87e55bc04fc9def714ae4340620fed6385e55bc04fc9def714ae4340620fed6385e55bc0d03f660c18ae4340bbf2599e87e55bc0d03f660c18ae4340
  bbox:
  - -111.5864025
  - 39.3600149
  - -111.5862665
  - 39.3601089
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 3.0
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

# 78002689 — Peterson, Canute, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Two-story five-over-five double-depth I-form brick/stone house 1869, rectangular symmetrical broadside front five bays, central Federal doorbays, paired 6/6 sash, boxed cornice returns paired brackets/dentils/frieze, three chimneys, front porch + balcony. Photos p.1 viewed (five-bay front).

## Match decision

Score 35.1, dist 4.9 m, 122 m2, margin 10 over 836 m2 merged block rejected by size; accepted. Trace 11.7x10.4 m fits I-form.
Anchor = footprint ring vertex-mean (-111.58633449999999, 39.360061900000005),
never the NRHP point [-111.58644718099998, 39.36003190900004]. Footprint 121.6 m2,
dist 4.9 m, score 35.1, sources ['Esri Community Maps'],
name None. Duplicate-GERS check within tranche UT-14: chosen GERS
used by this model only (asserted in tranche result).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: wall texture + baseColorFactor, dark-glass accent,
   trim bands, brackets/columns/chimneys as documented; lettering not modelled.

Heights: eave 6.6 m, total 9.4 m. Eave 6.6 m two-story, ridge 9.4 m.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO text/photos
sufficient or labelled inference where PDFs not digitized).

## Judge reviews

# Judge — 78002689 (UT-14, independent, stage-4 gate)

Independent judge; did not sculpt this model. Rendered candidate.gltf with pipeline/render_gltf_png.py plus extra azimuths (az45/135/225/315 where rendered, otherwise az45/225 opposite pair covering west/north facades), palette checked from glTF materials, compared vs cache-ut14 nomination photos (where digitized) and Section 7 / README evidence. Candidate = rounds/stage-3.gltf (hash-verified).

Final scores: 4/4/3/3/4 = 3.60
Verdict: PASS
Largest discrepancy: Five-over-five I-form broadside, central doorbays and porch/balcony read in opposite azimuth; brick over-saturated and paired brackets/dentils/frieze are faint.
footprintProblem: none
Fix instructions: Desaturate brick/stone tone, add boxed cornice returns, paired brackets/dentils, three chimneys at correct scale.
Regression check: candidate is stage-3 unchanged; no massing/opening regression vs stage-2 evident — openings are regular bays in geometry (bowtie shards in painter renders are a centroid-sort artifact, not irregular window geometry); silhouette detail checked against photo/Section 7 as above. Identity-held: no.
