---
nrhp_ref: '100012522'
name: Citizens National Bank of Belington
state: west-virginia
county: barbour
city: Belington
address: 5 Crim Avenue
gers_id: c2af8cb1-4a90-49fe-a08b-94af5d0596a8
overture_version: 1
status: finished
held_reason: null
lon: -79.935692375
lat: 39.025335975
eave_height_m: 11.4
total_height_m: 12.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100012522.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100012522.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100012522
anchor:
  lon: -79.935692375
  lat: 39.025335975
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000b0f6c143e2fb53c04f8b660a42834340623c39f9e3fb53c0d068064c3b83434074965984e2fb53c0c41ca9633a83434051f4c0c7e0fb53c032022a1c41834340b0f6c143e2fb53c04f8b660a42834340
  bbox:
  - -79.9357894
  - 39.0252194
  - -79.9355945
  - 39.0254529
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100012522 — Citizens National Bank of Belington

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (stage-3 = candidate, pending judge).

## Evidence

Romanesque Revival bank c.1902, 3-story red brick, 28 ft on Bridge St by 81 ft on Crim Ave, south 3 bays and east 6 bays, grand stone arches at ground, paired 1/1 windows second, arched paired windows with fanlights third, recessed bays between brick pilasters with rusticated stone bases/caps, corner entrance, storefronts, rusticated belt course, pressed-tin cornice, parapets with stone coping, flat/low roof. Substitute SHPO form; photos: brick east facade, stone arches, storefronts, arched upper windows.
Substitute source: WV SHPO nomination form https://wvculture.org/wp-content/uploads/2025/10/WV_BarbourCo_CitizensNatlBankofBelington_form.pdf (NPS Text/Photos not digitized).

## Match decision

Point-in-footprint + polygon-overlap 0.98 score 119.5, 204.5 m2 24.5x8.4 m matching 81x28 ft; accepted. NPS PDFs placeholder, SHPO substitute labelled.
Anchor = footprint ring vertex-mean (-79.935692375, 39.025335975),
never the NRHP point [-79.93568265321892, 39.02534260279317]. Footprint 204.5 m2,
dist 0.0 m, score 119.5, sources ['OpenStreetMap'],
name None. Duplicate-GERS check within tranche: chosen GERS
used by this model only (see tranche flags for shared/wrong claims).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 11.4 m, total 12.2 m from nomination
description + photo proportion; Overture height None not used as eave.

## Review

Pending independent judge; sculptor did not self-judge. Status held.

## Stage 5

Stage 5 fix (judge 3.40 HELD, pending re-judge): east upper windows corrected to six even pairs (t=0.58 singleton removed), ground arch behind corner door suppressed with fanlight added, storefront glazing + paired windows added to previously blank long/short elevations (undocumented elevations given documented rhythm, not left blank), rusticated stone arch piers and pilaster bases/caps in pale trim, hip roof replaced by flat roof concealed behind parapet with stone coping. Rebuilt, rounds/stage-5.gltf == candidate.gltf, render.png regenerated and viewed.
Status remains HELD pending independent re-judge; fixer did not judge.

## Judge reviews

# JUDGE — 100012522 Citizens National Bank of Belington

Independent judge (did not sculpt). Evidence: SHPO substitute form in cache-wv6 (NPS PDFs placeholder), README evidence/match, render-100012522.png, sculpt.py inspected. Pass bar: mean >=3.5, no category <3, footprint fit >=3.

| Category | Score /5 | Notes |
|---|---|---|
| Massing/roof | 3.5 | 3-storey flat/parapet block at documented 81x28 ft proportions; shallow hip roof plane reads above parapet instead of concealed flat roof. |
| Openings/bays | 3.0 | East 6 grand arches and paired upper windows present, but pairing breaks at t=0.58 singleton, corner door overlaps t=0.9 arch, and west/north elevations are wholly blank in render. |
| Features | 3.0 | Pilasters, belt course, brackets and cornice band present on one facade only; rusticated stone arch surrounds, storefront glazing and fanlights are token/absent. |
| Materials/color | 3.5 | Red brick with pale trim correct; stone arches/bases not materially distinct from brick. |
| Footprint fit | 4.0 | Point-in-footprint score 119.5, 204.5 m2, 24.5x8.4 m matching 81x28 ft; rectangle traces footprint well. |

Final scores: 3.5/3.0/3.0/3.5/4.0 = 3.40
Verdict: HELD
Largest discrepancy: Only two elevations carry openings and the paired-window rhythm breaks, so the blank rendered sides read as a plain brick warehouse, not the Romanesque bank.
Specific fix instructions:
- Fix east upper pairing to six even pairs (remove/reposition t=0.58 singleton) and suppress the ground arch behind the corner door.
- Add documented openings/storefront glazing to any street-facing blank elevation; verify west/north treatment against SHPO photos before leaving blank.
- Model rusticated stone arch surrounds/bases in pale stone and flatten/conceal roof behind parapet with stone coping.
- Regression/detail: bay rhythm currently irregular at pair break; silhouette parapet correct, no spire/signage error; pressed-tin cornice brackets present.

footprintProblem: none

## Re-judge — stage 5 (independent, did not sculpt/fix)
Verified candidate==rounds/stage-5.gltf and viewed render.png against SHPO sheet/README. Fixes land: flat roof now concealed behind parapet with pale coping, previously blank elevations carry storefront glazing and paired upper windows, pale stone piers/pilaster bases read against red brick, and no arch is visibly trapped behind the corner door. Regression/detail: upper pairing is broadly even though arch-head triangulation makes some openings look notched, ground storefronts are dark slabs rather than glazed shopfronts, and fanlights/rustication remain token; no spire/signage error and parapet silhouette is correct. Footprint fit remains strong (204.5 m2, 24.5x8.4 m vs documented 81x28 ft).
Final scores: 3.5/3.5/3.5/3.5/4.0 = 3.60
Verdict: PASS
Largest discrepancy: Storefront glazing and rusticated arch detail are still token dark slabs/notched arches rather than the photographed Romanesque stonework.
footprintProblem: none
