---
nrhp_ref: '79003312'
name: Indian Mission School
state: delaware
county: sussex
city: Millsboro
address: Rt. 24 between CR 312A and 313A
gers_id: 9f2b8acc-bee5-472e-829b-10b5ae29199a
overture_version: 2
status: finished
lon: -75.21169677500001
lat: 38.606056425
eave_height_m: 3.7
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79003312.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79003312.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79003312
anchor:
  lon: -75.21169677500001
  lat: 38.606056425
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000f93c354d8ecd52c043c29c45944d4340358930348dcd52c051f28f63904d4340ad80e7838acd52c050487c38924d4340530438bd8bcd52c0d1d27025964d4340f93c354d8ecd52c043c29c45944d4340
  bbox:
  - -75.2118104
  - 38.6059689
  - -75.2115793
  - 38.6061446
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: 29907a9d-62ce-437f-a64f-efed83edde55
  judge_agent: cd9aa44a-f7da-46f0-830a-2b9b51e9172a
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79003312 — Indian Mission School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge. Status held (unjudged).

## Evidence

Text Sec.7 (item 6): 'one-story educational facility... exterior load-bearing walls are constructed with masonry units covered with stucco, surmounted by a gable roof with composition shingles and a simple cornice with returns. The main facade features a concrete block covered entrance. The windows are both 6/6 and 9/9 double hung sashes.' Fronts south side of Rt.24 (facade NW). Photos PDF not digitized; photo embedded in Text PDF p.6 (view to southeast) viewed: stucco block, broad dark gable slope to NW facade, small pedimented entrance portico at centre with 'Nanticoke Indian Center' sign (lettering not modelled), large sash windows flanking.

## Match decision

Top candidate chosen: point-in-footprint, score 90.0, dist 0.0 m, area 221.1 m2, Overture name 'Nanticoke Indian Association' (the school's later use per text). Near-square footprint 15.5x14.8 m in frame u NE 25deg; small shed candidates nearby rejected by size/use.
Chosen GERS 9f2b8acc-bee5-472e-829b-10b5ae29199a v2, score 90.0, dist 0.0 m, area 221.1 m2, Overture height 3.615231990814209, name 'Nanticoke Indian Association', evidence ['point-in-footprint', 'dist 0.0m']. NRHP point [-75.21163924399997, 38.60602560900003] (never the anchor). Anchor = footprint ring vertex-mean (-75.21169677500001, 38.606056425), unverified. No Mapillary used; NPS text/photo sufficient.

## Model / stages / heights

One-story stucco masonry block eave 3.7/ridge 6.4 (ridge NE-SW parallel to NW facade), cornice-with-returns band, concrete-block pedimented entrance portico centre NW facade, 6/6 and 9/9 sash windows (larger 9/9 on facade), side/rear sash rhythm inferred.

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photo.
3. Materials/refinement: palette/texture (ashlar), trim bands, cornices/chimneys/dormers/porch as documented; lettering not modelled.

Heights: eave 3.7 m, total 6.4 m. Eave 3.7/ridge 6.4 m from Text p.6 photo proportions (one story, broad gable); Overture height 3.62 m consistent with eave.

## Uncertainties

Side/rear window counts inferred (single photo); footprint depth (14.8 m) is large for the photographed block and may include a rear addition — modelled as one block, flagged; stucco colour from photo tone only.

## Judge reviews

Final scores: 3.5/3.5/3.5/3.5/3.5 = 3.5
Verdict: PASS
Largest discrepancy: Near-square deep block may swallow a rear addition; side/rear fenestration is inferred from a single facade photo.
footprintProblem: none

Scores are massing/openings/features/materials/footprint. Separate critical judge; did not sculpt. Compared README+sculpt.py, fresh render, Text Sec.7 item 6 and the embedded facade photo (cache-S2B; Photos PDF not digitized).
Justification: One-story stucco masonry block, broad composition-shingle gable parallel to the NW facade, cornice band, central concrete-block pedimented covered entrance and large regular sash windows either side all match text/photo. Side/rear 6/6 rhythm is plausible inference, window regularity is clean with no regression artefacts, and stucco/dark-roof palette is right (renderer ignores wall texture). Deductions: footprint depth (14.8 m) makes the block deeper/near-square versus the photographed facade proportions and may include a rear addition modelled as one volume; cornice returns and signage are only token/absent.
Identity: confident — point-in-footprint (score 90) and Overture name 'Nanticoke Indian Association' matches the school's documented later use.
