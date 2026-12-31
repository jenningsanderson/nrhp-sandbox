---
nrhp_ref: '100007963'
name: St. Columba's, the Berkeley Memorial Chapel
state: rhode-island
county: Newport
city: Middletown
address: 55 Vaucluse Ave.
gers_id: 1b8b355f-ee01-44c2-982c-f7db15b679a7
overture_version: 4
status: finished
lon: -71.2420915
lat: 41.507096
eave_height_m: 4.6
total_height_m: 11.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100007963.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100007963.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100007963
  nomination_ri: https://preservation.ri.gov/sites/g/files/xkgbur406/files/2022-08/midd_vaucluse-ave-55_st-columba%27s.pdf
  note: NPS pdfhost Text/Photos returned placeholder; RIHPHC nomination used
sculpt: sculpt.py
anchor:
  lon: -71.2420915
  lat: 41.507096
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000017c9682e81cf51c095850a69e8c044403293a8177ccf51c0fb0e3455e6c044409128b4ac7bcf51c01e6915a2e8c04440775e74c380cf51c0b8dfebb5eac0444017c9682e81cf51c095850a69e8c04440
  bbox:
  - -71.2422596
  - 41.5070292
  - -71.2419235
  - 41.5071628
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 00071ee5-dfa5-41e7-835f-c47b7339687d
  judge_agent: 2f041b42-80c2-4648-b493-cacfbde77c4f
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100007963 — St. Columba's, the Berkeley Memorial Chapel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate). Stage-3 = candidate, verified
by standalone rerun (hash equality) 2026-12-31. Rendered facade-facing
(`render.png`) and compared with nomination photos/text. **Sculptor only —
awaiting independent judge; no score/verdict claimed.**

## Evidence (nomination Section 7 read; photos viewed where digitized)

1884-86 Wilson Eyre English Gothic Revival stone chapel; nave 'approximately 65 feet long by 24 feet wide', chancel 25x18ft east, shed ells north of chancel (sacristy/organ), schist+granite random bond pinkish-brown mortar, slate steep gable, buttresses delineating four nave bays (diagonal at corners), gabled bell cote west with pointed-arch bell opening, brownstone cross east gable, south-west gable porch, four pointed-arch stained windows each nave side, large west window, triple lancet east chancel.

## Match decision

Chosen 1b8b355f v4 score90 point-in-footprint area213.2m2 (26.8x8.0m plan matches nave+chancel).
Chosen GERS 1b8b355f-ee01-44c2-982c-f7db15b679a7 (Overture version 4, 2026-12-16.0).
Anchor = footprint ring vertex-mean (-71.24209155, 41.50709600), never the NRHP point.

## Model / stages / heights

1. Massing from Overture footprint plan/orientation and documented form
   (documented size inset/centred where footprint is merged/oversize).
2. Openings/features from Section 7 + photos (see evidence); opening planes
   proud of panelized walls, subdivided glazing.
3. Materials/refinement: explicit documented `baseColorFactor` on every
   material (wall/roof/accent/trim) in `sculpt.py`; eave 4.6 m,
   total 11.4 m from documented stories/form.
Gaps/inference: unseen elevations follow documented rhythm; fine ornament
is bands/blocks; lettering is a plain band/tablet, not modelled text.
Held, publishable false, awaiting independent judge.

## Judge reviews

# Judge review — 100007963 St. Columba's Chapel (Newport tranche N2, independent judge)

Final scores: 4/4/3/3.5/4 = 3.70
Verdict: PASS
Largest discrepancy: Bell cote is a pyramid-capped tower rather than gabled stone cote flush with west gable
footprintProblem: none

Pass bar: mean>=3.5, no category <3, footprint>=3. Categories M/O/F/Mat/FP = massing-roof/openings-bays/features/materials-colour/footprint-fit.

Method: candidate.gltf sha256 verified equal to rounds/stage-3.gltf. Read README match/evidence and nomination Section 7/photos in cache-newport-2 (RIHPHC substitutions where NPS pdfhost was placeholder). Own z-buffer renders at azimuths 0/90/180/270 in cache-newport-2/judge-renders/100007963-judge.png, compared with photos; 66000014/66000015 rendered first by judge (sculptor renders had timed out). Regression/detail check: window regularity, silhouette vs text/photos, invented features.

## Identity / match
Identity confident: point-in-footprint; 26.8x8.0 m plan matches nave ~65x24 ft plus 25x18 ft chancel.

## Justification
Steep slate gables, telescoping chancel, south-west porch, four pointed nave windows per side between buttresses, large west window and east triple lancet all read against RIHPHC photos. Schist/granite brown stone and slate colours explicit. Deductions: bell cote silhouette (tower+pyramid vs gabled cote with pointed bell opening), buttresses are plain blocks without sloped brownstone coping/diagonal corners, cross sits at nave/chancel junction, chancel south windows are inferred, glazing is flat blue without tracery.

## Stage-5 fix list
- Optional stage-5: reshape bell cote to gabled stone cote, slope buttress copings, move cross to east nave gable peak.
