---
nrhp_ref: '87001586'
name: Jefferson County Courthouse
state: idaho
county: jefferson
city: Rigby
address: 134 N. Clark
gers_id: eb2e541d-7bb9-4db2-a27a-711e32ec5874
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.911311475
lat: 43.673050825
eave_height_m: 9.0
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001586.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001586.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001586
sculpt: sculpt.py
anchor:
  lon: -111.911311475
  lat: 43.673050825
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000241a93b451fa5bc038fb5e9e29d64540b110c24854fa5bc07fefdbb529d64540a5d8d13854fa5bc0ec4fe27327d64540f8fe06ed55fa5bc0f226bf4527d64540ecc616dd55fa5bc0a26e563321d64540964eda0a50fa5bc05a04108821d645405a3629bb4ffa5bc0a4e59bc827d6454018e2a2a451fa5bc0b6f468aa27d64540241a93b451fa5bc038fb5e9e29d64540
  bbox:
  - -111.9114945
  - 43.6728882
  - -111.9111164
  - 43.6731479
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 87001586 — Jefferson County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; building now bank use per Overture name. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

1938 Art Deco WPA courthouse, detached two-story on raised basement, original T-plan modified by one-story side/rear additions, five-bay front with centered outset stepped-up entrance, dark-brown to light-tan mottled brick common bond, concrete foundation, flat roof, multi-light steel sash with operable inner sash, cream/blue/orange foliate terra cotta at entry surround/capping course/sills and incised 'Courthouse' panel atop entry bay (lettering not modelled), brick-header row below capping, soldier string courses/lintels, original Art Deco lamps flanking entrance. Photo 1 viewed (five-bay front, stepped entry, one-story side additions).

## Match decision

Chosen named 'D.L. Evans Bank' eb2e541d 705.8m2 true dist 2.3m south - courthouse building in bank reuse, T/addition outline; Zions Bank 462m2 49.6m rejected (different bank building). Original score/distM not trusted (offset bug); true distance recomputed.
Chosen GERS `eb2e541d-7bb9-4db2-a27a-711e32ec5874` v1, true dist 2.3 m, area 705.8 m², Overture 2026-12-16.0.
Anchor = footprint ring vertex-mean (-111.911311475, 43.673050825), never the NRHP point.
Note: idaho-matches.json score/distM have a known systematic offset bug and were
not trusted; distances above are recomputed from candidate outline vs NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted 30.4×28.7 m u/v bounds (u at 0°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, signs/crosses only as documented; lettering not modelled.

Heights eave 9.0 m / total 10.4 m from nomination form, stated dimensions and
photo proportion. Palette wall [0.48, 0.34, 0.26, 1], roof [0.4, 0.38, 0.35, 1], accent [0.85, 0.78, 0.62, 1], texture brick.
Gaps: unseen elevations follow documented rhythm; merged/assumptive portions flagged
in held_reason and match decision. Mapillary not used — NPS text/photos sufficient
(or, where photos not digitized, text dimensions used and flagged).

Stage-5 fix (2026-12-30): one-story side/rear additions roofed with flat slabs + parapet trim (no open wall boxes/courtyard void), main flat roof capped, stepped entry with terra-cotta surround tiers and flanking Art Deco lamps, regular five-bay multi-light sash. `rounds/stage-5.gltf` = candidate; sculpt.py verified run. Awaiting re-judge; no scores claimed.

Stage-6 fix (2026-12-30): flat roofs thin and inset behind parapet bands on main block and additions (no heavy pitched-looking slabs/overhangs); terra-cotta entry tiers/panel strengthened; plain multi-light grid sash, no X. Merged T/addition outline cap remains. `rounds/stage-6.gltf` = candidate; sculpt.py verified run; render-checked for window regularity/silhouette/orientation. Awaiting re-judge; no scores claimed.

## Judge reviews

# Judge — 87001586 Jefferson County Courthouse (jefferson, Idaho)

Independent critical judge (did not sculpt this model). Compared candidate.gltf renders (both isometric sides) against nomination Section 7 text and Photos PDF in cache-tranche1-4 (Ririe 100003924 photos not digitized, text only), plus corrected-candidates.json true distances. Categories: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Wall texture is embedded in the glTF; the flat renderer's tan default was not scored as wall color. Window regularity and silhouette details checked explicitly.

Scores: 2/4/3/3/3 = 3.0
Verdict: HELD
Largest discrepancy: One-story side/rear additions are roofless open wall boxes forming a courtyard void; five-bay front is present in openings but entry terra-cotta/lamps are weak
footprintProblem: merged-footprint

Photo: two-story Art Deco brick courthouse on raised basement, five-bay front, centered stepped entry, flat roof, side additions. Model footprint is the named bank-reuse building (705.8 m2, 2.3 m) and front rhythm is right, but addition massing/roofs are broken. Fix: cap additions, strengthen entry surround.

## Independent re-judge (stage-5, 2026-12-30)

Final scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: additions roofed and five-bay front/stepped entry/lamps read vs stage-3 open boxes, but flat roofs render as heavy pitched-looking slabs with overhangs vs parapet flat roof, terra-cotta entry tiers are weak and multi-light sash carry X mullions
footprintProblem: merged-footprint — named bank-reuse 705.8 m2 outline at 2.3 m includes T-plan plus one-story side/rear additions; main-block extent not separately outline-verified

## Independent re-judge (stage-6, 2026-12-30)

Final scores: 3/4/3/3/3 = 3.20
Verdict: HELD
Largest discrepancy: five-bay front, stepped terra-cotta entry and regular plain multi-light grid sash with thin flat roofs inset behind parapets improved with no regression, but addition sprawl still obscures the two-story-on-raised-basement main block and terra-cotta/lamps remain weak
footprintProblem: merged-footprint — named bank-reuse 705.8 m2 outline at 2.3 m includes T-plan plus one-story side/rear additions; main-block extent not separately outline-verified
