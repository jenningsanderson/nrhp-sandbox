---
nrhp_ref: 87002167
name: Fontenelle Apartments
state: utah
county: weber
city: Ogden
address: 2465--2475 Monroe Ave.
gers_id: b338078a-f8de-4129-80f0-d9940c897f0f
overture_version: 3
status: finished
lon: -111.95963024
lat: 41.22110184
eave_height_m: 11.4
total_height_m: 12.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87002167.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87002167.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87002167
anchor:
  lon: -111.95963024
  lat: 41.22110184
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000800000030a6f4a768fd5bc08c84b69c4b9c44409be61da768fd5bc02a6ad553509c44402231e6536cfd5bc01e60f767509c4440f2ac495c6cfd5bc0320ba30f4c9c4440876c205d6cfd5bc062331bbf4b9c444059ac3cdc69fd5bc0867fc7a64b9c444065cd23da69fd5bc0867fc7a64b9c444030a6f4a768fd5bc08c84b69c4b9c4440
  bbox:
  - -111.9597396850586
  - 41.22105407714844
  - -111.95951080322266
  - 41.22121047973633
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 2e2a0acc-af86-4629-b690-cbd857830822
  judge_agent: b6c8ebfd-3a9f-4fd7-a530-cece8b1522ee
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: null
---

# 87002167 — Fontenelle Apartments

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).
Section 7 read from nomination Text PDF (cache-ut16).

## Evidence

1924-27 Fontenelle: 3-story brick raised basement flat roof, narrow end to Monroe, 16 units, Spanish Colonial Revival overtones, cast stone trim, terra cotta entry, Spanish/ceramic tiles, undulating parapet, cast-stone Prairie motifs atop pilasters, large segmentally arched windows above entry, paired/quadruplet casements. Photo p.1: west facade, arched entry windows, tile parapet.

## Match decision

Nearest 4.6 m score 35.4 margin 13.7, 298 m2 3 floors converging narrow-end plan; accepted.
Anchor = footprint ring vertex-mean (-111.95963024, 41.22110184),
never the NRHP point [-111.95970347699995, 41.22101969500005]. Footprint 301 m2,
Overture version 3, sources ['Esri Community Maps', 'Microsoft ML Buildings'], name None,
height 6.25248384475708, floors 3. Duplicate-GERS check:
chosen GERS used by this model only in UT-16 and not in tranche-ut12.json
(asserted in generator); neighbouring duplicate/split traces noted above where relevant.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture with baseColorFactor, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 11.4 m, total 12.9 m. 3 stories + raised basement eave 11.4, cornice 11.950000000000001, chimney 12.9; flat roof flat.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Judge reviews

# Judge review - 87002167 Fontenelle Apartments (UT-16, independent judge)

Independent judge (did not sculpt this model). Rendered candidate.gltf at
azimuths 45/225 (plus 135/315 where the front was edge-on), compared with
nomination Photos p.1 (cache-ut16) and Section 7 evidence in README.
Painter note: the flat renderer ignores the embedded wall texture and
shading, so cream panel colour and dark flat roof planes are renderer
artifacts, not geometry; materials scored from the glTF texture/palette
and documented materials. Pass bar: mean >= 3.5, no category < 3,
footprint fit >= 3. Identity-held models stay HELD unless proven.

Scores (massing/openings/features/materials/footprint-fit):
Final scores: 4/3/4/3/4 = 3.60
Verdict: PASS
Largest discrepancy: Cast-stone/terra-cotta entry and tile detail simplified; side bays regularised
footprintProblem: none
Fix instructions: Add terra-cotta entry surround, tile parapet colour, Prairie pilaster motifs

Regression check: candidate = stage-3 (identical triangle count); stage1->2->3 added openings/features without removing massing. Window/bay regularity checked in az45/225 renders - no irregular overlapping openings beyond panelisation. Silhouette details checked against photo/Section 7 (see largest discrepancy).
