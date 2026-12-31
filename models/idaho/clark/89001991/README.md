---
nrhp_ref: '89001991'
name: Spencer Rock House
state: idaho
county: clark
city: Spencer
address: Off US 91 at Huntley Canyon
gers_id: 61022a7a-6911-426c-a0f8-a077044e6677
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.18957725
lat: 44.36358025
eave_height_m: 4.4
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89001991.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89001991.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89001991
sculpt: sculpt.py
anchor:
  lon: -112.18957725
  lat: 44.36358025
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000009622f94a200c5cc0895fb1868b2e46402fdb4e5b230c5cc0009013268c2e4640dc662ac4230c5cc01497e315882e46402b6c06b8200c5cc0cdea1d6e872e46409622f94a200c5cc0895fb1868b2e4640
  bbox:
  - -112.189697265625
  - 44.36350631713867
  - -112.18946838378906
  - 44.3636589050293
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 89001991 — Spencer Rock House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; assumptive nearest-footprint match. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed)

1919 two-storied side-gabled rough-cut igneous fieldstone Craftsman house, balanced rectangle appearing square with front/back porches sun/utility rooms, three shed dormers evenly across front (east) and one large rear shed dormer, moderately steep roof exposed rafters east/west, metal roof, full-width front porch under main roof concrete with partial stone walls concrete cap, four 2ft-square stone porch supports, three long concrete steps to front door and narrower steps south end, stone chimney. Photos front from east viewed. Accompanying barn not modelled.

## Match decision

Chosen GERS `61022a7a-6911-426c-a0f8-a077044e6677` v4, true dist 10.8 m,
area 210.7 m², sources ['Microsoft ML Buildings']. Nearest footprint 10.8 m, 210.7 m2, 15.7x14.9 m; fits house+porches square plan. Assumptive nearest<=25 m flagged (off US 91).
Note: supplied idaho-matches.json scores/distances contain a scaling bug
(scaled outline vs origin; point-in flags ~120 m east of NRHP points), so
distances/identity here were recomputed from Overture 2026-12-16.0 outlines
in the tranche cache against the NRHP point, name and nomination dimensions.
Anchor = footprint ring vertex-mean (-112.189577250, 44.363580250), never the NRHP point
(-112.18937760899996, 44.36370339400003).

## Model / stages / palette / heights

1. Massing: footprint-rooted 18.3×17.5 m envelope on footprint axes
   (u at 8°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 4.4 m / total 8.6 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Stage-5 fix (HELD round, tranche1-3)

True shed dormers: three evenly spaced across east front with paired casements, one large rear shed dormer; full-width porch under main roof with partial stone wall, continuous concrete cap and four 2 ft stone supports; envelope reconciled to 14.8 x 15.2 m footprint scale; tripartite front windows with concrete lintels/sills, exposed rafters, stone coursing. ASSUMPTIVE nearest-footprint identity cap remains.
`rounds/stage-5.gltf` = `candidate.gltf` (verified run of clean `sculpt.py`).
Awaiting re-judge; JUDGE.md and county index unchanged by this round.

## Stage 6 fix

Ridge lowered 8.6->8.0 m for the 1.5-storey photo massing; shed dormers lowered with stone cheek triangles and fasciae closing the floating-slab gap (front three and rear large); walls darkened to fieldstone brown-grey with five coursing bands and staggered vertical stone joints. ASSUMPTIVE nearest-footprint identity cap remains.
`rounds/stage-6.gltf` = `candidate.gltf` (verified no-arg run of clean `sculpt.py`).
Awaiting re-judge; JUDGE.md unchanged by this round.

## Judge reviews

# Judge review — 89001991 Spencer Rock House

Independent critical judge (did not sculpt this model). Render of
`candidate.gltf` inspected against nomination Section 7 text and Photos
PDF sheets in the tranche cache; identity checked against `rematch.json`
true distances (recomputed from Overture outlines, not the scaled
idaho-matches.json). Regression/detail pass: window regularity, bay
rhythm and silhouette details checked against text+photos; unseen
elevations are undocumented, not credited as verified.

Scores: massing=3.0 openings=3.0 features=2.5 materials=3.5 footprint=3.0 mean=3.00
Verdict: HELD-QUALITY (shipped, noted)
Largest discrepancy: Three front dormers are gabled approximations, not the evenly spaced shed dormers across the east front in Section 7/photos, and the main roof swallows the full-width porch instead of porch-under-main-roof with stone supports reading clearly.
footprintProblem: unsure-match

Identity: ASSUMPTIVE nearest-footprint match at 10.8 m, 210.7 m2; modelled envelope 18.3x17.6 m exceeds the 15.7x14.9 m footprint claim - flagged, identity by nearest rule off US 91 only.

Notes: Side-gabled stone massing, metal roof, chimney, porch deck/supports and steps present. Rough-cut fieldstone palette plausible but walls read smooth beige; exposed rafters absent. Rear large shed dormer also gabled.

Fixes for next round: True shed dormers front (3) and rear (1 large), porch roof/support clarity, stone texture, reconcile envelope with footprint.

Pass bar: mean >=3.5, no category <3, footprint >=3. Ship everything
with quality noted either way; a held verdict triggers another round,
not exclusion.

## Independent re-judge (stage-5, tranche1-3)
Render (4 azimuths, candidate.gltf = rounds/stage-5.gltf verified) vs Section 7 + nomination photos; stage-3 regression/orientation check done. Scores massing/openings/features/materials/footprint.
Final scores: 3.0/3.5/3.5/3.0/3.0 = 3.20
Verdict: HELD
Largest discrepancy: Three front shed dormers, large rear shed dormer and porch-under-main-roof on stone supports now present, but dormer roofs are flat floating slabs, walls read as smooth beige with coursing lines not rough fieldstone, and two full storeys overstate the 1.5-storey photo massing. ASSUMPTIVE nearest-footprint identity cap applies.
footprintProblem: unsure-match

## Independent re-judge — stage-6 (2026-12-30)

Independent re-judge (not sculptor/fixer). Rendered rounds/stage-6.gltf at four rotations (0/90/180/270) vs nomination Section 7 text and Photos PDF in local cache (tranche1/wave1; no NPS fetch needed), checked regression/orientation against prior JUDGE above. Categories: massing/roof, openings/bays, features, materials/color, footprint fit. Embedded wall texture scored from glTF material, flat-render tan default not scored as wall color. Pass: mean>=3.5, none<3, footprint>=3; merged/unsure-match/demolished identity caps held honestly.
Final scores: 3.5/3.5/3.5/3/2.5 = 3.20
Verdict: HELD
Largest discrepancy: Dormers seated with cheeks, ridge lowered, stone coursing/joints added, but walls still smooth vs rough fieldstone and assumptive nearest-footprint identity cap stands
footprintProblem: unsure-match
