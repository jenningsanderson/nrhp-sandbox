---
nrhp_ref: '78001068'
name: Hotel Patrie
state: idaho
county: jefferson
city: Roberts
address: U.S. 91
gers_id: c0c31084-163e-4f28-9d01-354fd29396d8
overture_version: 2
status: finished
held_reason: null
lon: -112.127013143
lat: 43.721001971
eave_height_m: 7.6
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001068.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001068.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001068
sculpt: sculpt.py
anchor:
  lon: -112.127013143
  lat: 43.721001971
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f00000097c9703c1f085cc0f9bce2a947dc4540082692431f085cc036bc6aaf4fdc4540ca575de223085cc0664007a74fdc45400b19d9df23085cc0448a01124ddc454090d552e520085cc0c1070a174ddc4540073763e220085cc0a4face2f4adc4540e2fb879922085cc051fc732c4adc4540ee1c6f9722085cc02f7480bb47dc4540e3bca4d620085cc08272dbbe47dc4540195d39d620085cc088916f0047dc45408a01124d20085cc0b2101d0247dc454055617d4d20085cc029b7483547dc45406717c2201f085cc05336f63647dc454032772d211f085cc0f9bce2a947dc454097c9703c1f085cc0f9bce2a947dc4540
  bbox:
  - -112.1271902
  - 43.7209168
  - -112.1268999
  - 43.7211818
publishable: true
footprint_problem: unsure-match
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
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

# 78001068 — Hotel Patrie

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; facade orientation inferred from U-plan. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

U-shaped brick hotel built in three stages (1892 three bays right, 1915 three central, 1920s two left), eight bays wide, round arch rising from brick cornice in each section, segmental arches over openings except 1920s first-story door/windows (plate glass), double-hung sash elsewhere, 1892 lobby, former second-story balcony door, 1920s bar first floor, red paint coat, no exterior alterations/additions at nomination. Photo front and side viewed (long 8-bay facade left with corbelled cornice/arch, shorter side right, cafe storefront far left).

## Match decision

Chosen c0c31084 429.2m2 true dist 3.6m east, U-shaped outline matching nomination, height 8.1m two-story; REJECTED 367f20a7 37.2m2 3.9m shed at point. Long facade modelled east (+u) per U opening west; judge verify orientation. True distances recomputed; original score/distM not trusted.
Chosen GERS `c0c31084-163e-4f28-9d01-354fd29396d8` v2, true dist 3.6 m, area 429.2 m², Overture 2026-12-16.0.
Anchor = footprint ring vertex-mean (-112.127013143, 43.721001971), never the NRHP point.
Note: idaho-matches.json score/distM have a known systematic offset bug and were
not trusted; distances above are recomputed from candidate outline vs NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted 23.4×29.3 m u/v bounds (u at 0°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, signs/crosses only as documented; lettering not modelled.

Heights eave 7.6 m / total 8.6 m from nomination form, stated dimensions and
photo proportion. Palette wall [0.5, 0.24, 0.18, 1], roof [0.36, 0.3, 0.27, 1], accent [0.85, 0.8, 0.7, 1], texture brick.
Gaps: unseen elevations follow documented rhythm; merged/assumptive portions flagged
in held_reason and match decision. Mapillary not used — NPS text/photos sufficient
(or, where photos not digitized, text dimensions used and flagged).

Stage-5 fix (2026-12-30): round section arches (3+3+2 bays) raised on parapet panels, corbelled cornice band + bracket rows, 1920s storefront plate glass, U-arm flat roof slabs, regular segmental-arch sash. Facade orientation inferred from U-plan remains unverified - cap noted honestly. `rounds/stage-5.gltf` = candidate; sculpt.py verified run. Awaiting re-judge; no scores claimed.

Stage-6 fix (2026-12-30): segmental-arch plain sash (not pointed/star) on facade, sides, courtyard and U-arm ends (side elevation fenestrated); section arches enlarged rising from cornice; thin flat roofs inset behind parapets. Facade orientation still inferred/unverified. `rounds/stage-6.gltf` = candidate; sculpt.py verified run; render-checked for window regularity/silhouette/orientation. Awaiting re-judge; no scores claimed.

## Judge reviews

# Judge — 78001068 Hotel Patrie (jefferson, Idaho)

Independent critical judge (did not sculpt this model). Compared candidate.gltf renders (both isometric sides) against nomination Section 7 text and Photos PDF in cache-tranche1-4 (Ririe 100003924 photos not digitized, text only), plus corrected-candidates.json true distances. Categories: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Wall texture is embedded in the glTF; the flat renderer's tan default was not scored as wall color. Window regularity and silhouette details checked explicitly.

Scores: 3/3/2/4/3 = 3.0
Verdict: HELD
Largest discrepancy: Facade orientation inferred from U-plan (long facade modelled east) is unverified and section arches/corbelled cornice/storefront detail are weak
footprintProblem: unsure-match

Photo: U-shaped red-brick hotel, eight bays in three sections, round arch in cornice per section, segmental-arch sash. Model (429.2 m2, 3.6 m) captures U mass and bay rhythm; verify orientation and add cornice arches.

## Independent re-judge (stage-5, 2026-12-30)

Final scores: 3/3/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: U-plan two-story brick mass with section arches/cornice/storefront improved vs stage-3, but arches are small roof-edge panels, segmental-arch sash read pointed/star-mullioned, side elevation is near-blank and facade orientation remains inferred
footprintProblem: unsure-match — 429.2 m2 U outline at 3.6 m matches plan, but long-facade orientation is unverified

## Independent re-judge (stage-6, 2026-12-30)

Final scores: 4/4/3/4/3 = 3.60
Verdict: PASS
Largest discrepancy: U-plan two-story brick mass with exact eight-bay facade in elevation, plate-glass storefront bays, plain segmental sash on facade/sides/courtyard and thin inset flat roofs, no regression; largest gap is small stepped section-arch panels and weak corbelled cornice vs photo
footprintProblem: unsure-match — 429.2 m2 U outline at 3.6 m matches plan, but long-facade compass orientation is inferred/unverified, capped at 3
