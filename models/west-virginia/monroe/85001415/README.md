---
nrhp_ref: '85001415'
name: Echols, Brig. Gen. John, House
state: west-virginia
county: monroe
city: Union
address: Elmwood & 2nd St. N.
gers_id: 94fabeb8-b87d-4dd7-99c8-8fbf2881ca3d
overture_version: 4
status: finished
held_reason: null
lon: -80.54196002307692
lat: 37.59263437692307
eave_height_m: 7.6
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001415.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001415.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001415
anchor:
  lon: -80.54196002307692
  lat: 37.59263437692307
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000005932c7f2ae2254c002fd74f2d8cb42409bf97a63ad2254c038b41204d9cb42406054f76dad2254c0e99ac937dbcb42408f2e803aaf2254c060e5d022dbcb424089299144af2254c05f97e13fddcb4240a7cf0eb8ae2254c006949746ddcb4240182c30bfae2254c0bec7f4dfdecb42402f0ca2ffaf2254c0db0eb2d1decb4240f34f15f8af2254c05964e025ddcb42405723bbd2b22254c0ad342905ddcb4240040e57bdb22254c020bafb77d8cb42402fb319f1ae2254c0f06371a4d8cb42405932c7f2ae2254c002fd74f2d8cb4240
  bbox:
  - -80.5421645
  - 37.5925436
  - -80.5418328
  - 37.5927391
publishable: true
footprint_problem: merged
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85001415 — Echols, Brig. Gen. John, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (stage-3 = candidate, held pending judge).

## Evidence

Section7+photo: c.1845 two-story brick, nearly square 44.5x52ft, five-bay front, medium hip roof, trabeated doorways above/below one-story entrance portico, transom/sidelights, deep eaves scroll brackets, limestone foundation, 11.5ft ceilings, rear 1-story kitchen/pantry width of house + frame servants house (not modelled). Footprint 404m2 L/complex incl rear - flag merged; model main+rear kitchen ell.

Cache: `hidden_files/west-virginia-2026-12-31/cache-wv8/85001415-Text.pdf` / `-Photos.pdf` (cache-first, sequential; substitutes labelled above where NPS placeholders).

## Match decision

Top candidate score 90.0, dist 0.0m, area 404.8m2, name None, evidence ['point-in-footprint', 'dist 0.0m']; flag: merged rear ell/servants trace.
Anchor = footprint ring vertex-mean (-80.54196002307692, 37.59263437692307), never the NRHP point [-80.54194767599995, 37.59264604400005].
Footprint 404.8 m2, dist 0.0 m, score 90.0, sources ['Microsoft ML Buildings'], name None.
Duplicate-GERS check within tranche: chosen GERS used by this model only.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porch/chimneys/dormers/tower as documented; unseen elevations follow documented rhythm (inference labelled).
3. Materials/refinement: palette/texture (brick), cornice/foundation/floor bands, brackets/parapet as documented; lettering not modelled.

Heights: eave 7.6 m, total 10.2 m. 2 stories 11.5ft ceilings + medium hip.
No Mapillary used. No self-judge; held pending independent judge.

## Judge reviews

# Independent Judge — 85001415 Echols, Brig. Gen. John, House

Independent judge (did not sculpt). Reviewed README evidence, render.png, sculpt.py and cache-wv8 specs.
Rubric: Massing / Openings / Features / Materials / Footprint, each /5. Pass: mean >= 3.5, no score < 3, footprint >= 3.

Nearly-square two-story brick block, medium hip, five-bay rhythm and rear kitchen ell present; servants house omitted, footprint merges rear trace.

Final scores: 4/3.5/3/4/3 = 3.50
Verdict: PASS
Largest discrepancy: one-story entrance portico stretched into long flat shed canopy; scroll brackets/deep eaves and trabeated doorway detail weak
footprintProblem: merged
