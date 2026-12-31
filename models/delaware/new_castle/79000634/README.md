---
nrhp_ref: '79000634'
name: Harlan and Hollingsworth Office Building
state: delaware
county: new_castle
city: Wilmington
address: West St.
gers_id: 853dcad8-2056-43cf-ab3a-8603c97f3c81
overture_version: 2
status: finished
lon: -75.55603865
lat: 39.738414475
eave_height_m: 11.4
total_height_m: 13.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000634.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000634.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000634
anchor:
  lon: -75.55603865
  lat: 39.738414475
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000011000000dc46a8be98e352c0da006c4084de43409a82908799e352c0f9ddcf8481de434025bd5e5095e352c0195f0f817ede4340676a6d7594e352c07c04a33781de4340a2b030e994e352c0235d7d8681de43402b0a05b694e352c08850002082de4340a388563893e352c029d8351081de43405c24480092e352c0518df22785de43409c97d41a94e352c0d309b2af86de4340c0e3800294e352c06825adf886de43406cae3f2e96e352c0de978e9488de434024ffdd4c96e352c0f67d384888de4340f32c527298e352c0b4b684d789de4340ffebdcb499e352c0980ba6ab85de43401d50db2b98e352c057da988d84de4340b254cd6298e352c0a5eda9e683de4340dc46a8be98e352c0da006c4084de4340
  bbox:
  - -75.5562565
  - 39.7382356
  - -75.5557862
  - 39.7385816
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  - 4.5
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79000634 — Harlan and Hollingsworth Office Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf` (massing / openings / materials);
stage-3 = candidate (byte-identical copy), status held pending judge.
No Mapillary used; NPS nomination photos sufficient.

## Match decision

Identity confidence: confident — exact Overture name, point-in-footprint, score 115. Chosen GERS 853dcad8-2056-43cf-ab3a-8603c97f3c81 v2,
score 115.0, dist 0.0 m, area 889.1 m2,
Overture height 8.004680633544922, name 'Harlan and Hollingsworth Office Building', evidence ['point-in-footprint', 'dist 0.0m', "name-sim 1.00 'Harlan and Hollingsworth Office Building'"].
NRHP point [-75.55608727099997, 39.73832105300005] (never the anchor). Anchor = footprint ring
vertex-mean (-75.55603865, 39.738414475), unverified.

## Evidence

Sec.7: "three-story, detached, rectangular building with two small rear wings... faced with brick, laid in flemish bond... facade is stepped up to the center point where 'Harlan and Hollingsworth' is inscribed in a granite block in the central parapet. Centered on the facade is the main entry with classical pediment and stone pillars. Two large, decorated copper-faced bay windows project from each face of the right corner of the second story. The other windows... are very large multi-paned casement windows"; Photos 5-6 exterior.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture, trim bands, cornices,
   chimneys/dormers/portico features as documented; lettering not modelled.

Form modelled: Three-story Flemish-bond brick main bar + central facade projection + connector + rear-wing bar (H-plan courtyards), stepped central parapet with granite name block (lettering not modelled), pedimented entry on stone pillars, copper corner bay windows at east corner second story, large casement bays, low skylight ridges.
Heights: eave 11.4 m, total 13.0 m (see sculpt.py
height note). Rendered with pipeline/render_gltf_png.py and viewed;
dormer/cross-gable placement fixed after render check, stage-3 re-saved
= candidate.

## Uncertainties

Rear-wing heights/bays inferred from Photo 5; skylights approximated as low ridges; copper cornice represented by trim band. Anchor unverified.

## Judge reviews

# Judge NJ16 — 79000634 (separate critical judge, did not sculpt)

Final scores: 3.5/3.5/3.0/3.5/4.5 = 3.6
Verdict: PASS
Largest discrepancy: Copper corner bay windows are solid accent boxes with no glazing, and the triangular skylights are overscaled 28 m roof ridges.
footprintProblem: none

Identity: confident — exact Overture name, point-in-footprint, H-plan with rear bar matches Photos 5-6.
Justification: three-storey main bar, central projection, connector/rear bar and stepped central parapet correct in massing, flat roof/parapet silhouette broadly right despite skylight ridges; eleven regular large casement bays and tall floor windows match facade rhythm; pedimented entry on pillars, granite name block (lettering omitted), string courses and corner bays present but bays unglazed and copper cornice rendered as cream trim band; WALL brick [0.52,0.30,0.23] with brick texture apt, accent dark patina plausible for copper; footprint fit excellent. Regularity good, no window regression.
