---
nrhp_ref: '77000456'
name: Blackfoot LDS Tabernacle
state: idaho
county: bingham
city: Blackfoot
address: 120 S. Shilling St.
gers_id: dfd13ffa-baa4-48b3-b1f5-047b50cdcf37
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.343638286
lat: 43.186296
eave_height_m: 8.6
total_height_m: 9.35
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77000456.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77000456.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77000456
sculpt: sculpt.py
anchor:
  lon: -112.343638286
  lat: 43.186296
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f0000001f813ffcfc155cc0360186e5cf974540a98427f4fa155cc0a01b9ab2d3974540baa1293bfd155cc0ec504d49d697454044a51133fb155cc0556b6116da974540073f7100fd155cc09be3dc26dc974540d31742cefb155cc0f3c64961de974540d31742cefb155cc0881057cede9745408b37328ffc155cc0b1a371a8df9745400c94145800165cc011acaa97df974540c37fba8102165cc0f52ede8fdb974540f303577902165cc05116bebed69745405340daff00165cc0cf6bec12d59745405340daff00165cc0e10a28d4d3974540253e7782fd155cc0360186e5cf9745401f813ffcfc155cc0360186e5cf974540
  bbox:
  - -112.343903
  - 43.186032
  - -112.343442
  - 43.186513
footprint_problem: none
publishable: false
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 77000456 — Blackfoot LDS Tabernacle

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Blackfoot LDS Tabernacle: semi-circular two-story flat-roofed brick building, Georgian ornament, three outset entries (main centre, two narrower two-story side entries with double doors), three bays between entries, brickwork delineating stories, 1.5-story pilasters with plaster Georgian scroll finials connecting to oval windows, opalescent cathedral glass. Photo front from north: curved facade, oval windows top row, central arched entry.

## Match decision

Top candidate score 90 point-in-footprint, area 1333.3m2; outline itself is the semicircular plan. Rejected library name-sim 438m away.
Match confidence: high. Chosen GERS dfd13ffa-baa4-48b3-b1f5-047b50cdcf37 v4, score 90.0, dist 0.0m, area 1333.3m2, evidence ['point-in-footprint', 'dist 0.0m'].
Anchor = footprint ring vertex-mean (-112.343638286, 43.186296000), never the NRHP point [-112.34359232799994, 43.18645495900006].

## Model / stages / palette / heights

1. Massing: footprint-rooted 45.8x45.0 m model on footprint axes (u at 142.5°, centre offset 0.3,-1.4 m from anchor; front facade -v), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos; unseen faces kept plain/sparse, no invented regular grids.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses as documented; lettering not modelled.

Heights eave 8.6 m / total 9.2 m from nomination form, documented dimensions and photo proportion.
Wall [0.55, 0.28, 0.2, 1], roof [0.45, 0.45, 0.46, 1], accent [0.85, 0.78, 0.64, 1], texture brick.
Gaps: interior/rear details from text only where photos do not show them. Mapillary not used — NPS/SHPO text+photos were sufficient.

## Stage 5 fix (independent-judge HELD)

Plain dark-glazing sash/picture/arch/disc openings via local helpers (no X/star muntins; outward from model centre, not merged centroid), wall baseColorFactor so brick/stone/log colour reads without texture. dark brick semicircle, flat roof inset behind parapet (no disc slab), three outset Georgian entries, oval upper windows, pilasters/scroll finials, story band following curve. Stage-4 is the judge-gate copy of stage-3; stage-5 = candidate, verified no-arg run.

## Stage 6 fix (stage-5 rejudge HELD)

Three outset Georgian entries project further with columns, bold architraves/pediments and larger doors; pilasters project, scroll finials enlarged; story band thickened; oval upper windows full-size. Plain sash/openings only (no X/star muntins), documented materials, floating elements seated, merged/complex models kept inset at documented scale, facade orientation as documented; FOOTPRINTS/anchor unchanged. Stage-6 = candidate, verified no-arg run; `rounds/stage-6.gltf` is the candidate copy.

## Judge reviews

# Judge review — 77000456 Blackfoot LDS Tabernacle

Independent judge, stage-3 model (`rounds/stage-3.gltf`) rendered in 4 rotations and compared with nomination Section 7 and cached photos. Scores are massing/openings/features/materials/footprint-fit, each /5. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3.

Scores: 3/2/2/2/3 = 2.4
Verdict: HELD
Largest discrepancy: Semicircular plan capped by an overscaled flat disc/slab roof; Georgian entries, oval windows, pilasters/scroll finials and dark brick facade missing
footprintProblem: none

Curved facade geometry is the one success and footprint is point-in-footprint, but openings are floating linework, the three outset entries and story delineation do not read, and beige walls contradict the dark brick photo. Roof disc overhangs as a slab.

Final scores: 3/3/3/4/3 = 3.2
Verdict: HELD
Largest discrepancy: Dark brick semicircle, inset flat roof, oval windows/pilasters fix stage-3 disc/beige failures, but three outset Georgian entries and scroll finials/story delineation still weak at facade scale
footprintProblem: none

Final scores: 4/3/3/4/3 = 3.4
Verdict: HELD
Largest discrepancy: Semicircular dark-brick mass, projecting entries, pilasters and full-size oval windows improved vs stage-5, but height low vs photo, scroll finials/story delineation weak and rear blank
footprintProblem: none
