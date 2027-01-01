---
nrhp_ref: 05000399
name: Ashland Company Store
state: west-virginia
county: mcdowell
city: Ashland
address: WV 17
gers_id: 2af3bf49-3a91-4be8-9c62-60e646454fd9
overture_version: 1
status: finished
held_reason: null
lon: -81.35369906666666
lat: 37.40912263333333
eave_height_m: 7.2
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05000399.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05000399.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05000399
anchor:
  lon: -81.35369906666666
  lat: 37.40912263333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000e8cfc831a35654c0859feef263b44240e7c6f484a55654c0a2197a7a5bb44240005a4e9da25654c0a99a6a7759b4424042356fe6a15654c048ce78115cb442403bce2335a35654c0531ad6f95cb44240fbfbd698a15654c0986c3cd862b44240e8cfc831a35654c0859feef263b44240
  bbox:
  - -81.3538525
  - 37.4089803
  - -81.3536131
  - 37.4093002
publishable: true
footprint_problem: partial
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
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

# 05000399 — Ashland Company Store

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (stage-5 = candidate, held pending re-judge).
Render in `render.png`.
Stage 5 fix round (McDowell HELD, JUDGE.md fixes, cache-wv7 evidence re-checked): West wing now 8 ranked upper bays with the documented ground-floor sequence (2 sash, sealed window, display windows flanking the store entry, sealed window, single second-floor entry) and former pilaster portico; south facade 6 upper 2/2 sash over the asymmetrical 5 doors + 2 sash + 2 display windows; rear inner-Ell reduced to 7 ranked bays (3 ground windows bricked up) plus short-leg entry and two bays; assertive concrete/stone sills and lintels, brick/stone foundation distinguished, undocumented chimney removed. `rounds/stage-5.gltf` = `candidate.gltf`, pending independent re-judge; fixer did not judge.

## Evidence

c.1907 two-story brick company store/office, L-shaped two wings on brick/stone foundation, painted forest-green and very light green two-tone, low hipped roof green asphalt/rolled roofing with wide beaded-fir overhang, south short facade 5 doors + display windows under 6 2/2 sash, west long wing 8 bays 2/2 sash with display windows flanking store entry, concrete/stone sills and lintels, one-story north extension; separate wooden gym not modelled. Section 7 + Photos viewed (pale painted brick, low hip roof, ranked sash).


## Match decision

Top candidate score 115.0, exact name, point-in-footprint, 366.9 m2. Accepted; L footprint includes both wings, gym separate/excluded.
Anchor = footprint ring vertex-mean (-81.35369906666666, 37.40912263333333),
never the NRHP point [-81.35373592799994, 37.40924003500004]. Footprint 366.9 m2,
dist 0.0 m, score 115.0, sources ['OpenStreetMap'],
name Ashland Company Store. Footprint problem: partial: L wings in footprint; separate gym excluded.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 / substitute evidence and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 7.2 m, total 9.0 m. Eave 7.2 m / total 9.0 m from two stories (10-ft ceilings) + low hip photo proportion; no Overture height.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Review

Stage-5 fix applied per JUDGE.md; held pending independent re-judge. Fixer did not judge; JUDGE.md and county index unchanged by this round.

## Judge reviews

# JUDGE — 05000399 Ashland Company Store

Independent judge (did not sculpt). Evidence: nomination Text Section 7 and Photos in cache-wv7 (c.1907 two-story brick L-plan store/office, south short facade 5 doors + 2 sash + 2 display under 6 2/2 sash, west wing 8 ranked bays with display windows flanking store entry, one-story north extension, low hipped green roof with wide overhang, forest-green/very-light-green painted brick, concrete/stone sills and lintels; separate gym excluded); README, render.png and sculpt.py inspected, geometry not edited. Triangular shards in the render are a painter's-algorithm artifact, not scored as geometry. Bar: mean>=3.5, none<3, footprint>=3.

| Category | Score /5 | Notes |
|---|---|---|
| Massing/roof | 3.5 | Two two-story wings in an L plus one-story extension and low wide-overhang hip roofs read correctly; rectangular volumes only approximate the footprint and the chimney is undocumented. |
| Openings/bays | 3.0 | West display windows, store entry and ranked sash present, but only 7 upper west windows for 8 bays, south facade has 4 upper windows and no ground-floor sash/display windows for the documented 6-over-5-doors-plus-windows arrangement, and the rear gets 9 invented upper windows. |
| Features | 3.0 | Floor/eave bands and eave brackets present; assertive sills/lintels and the former entry portico are token/absent, foundation not distinguished. |
| Materials/color | 3.5 | Very-light-green painted brick walls with forest-green roof capture the two-tone scheme; trim contrast is weak. |
| Footprint fit | 4.0 | Exact-name, point-in-footprint, 366.9 m2; L footprint includes both wings, gym correctly excluded. |

Final scores: 3.5/3.0/3.0/3.5/4.0 = 3.40
Verdict: HELD
Largest discrepancy: Documented bay counts are off on both principal facades — 7 not 8 west upper bays and 4 not 6 south upper windows, with south ground-floor sash/display windows missing.
footprintProblem: partial

Specific fix instructions:
- Make the west wing 8 upper bays and the south facade 6 upper 2/2 sash over 5 doors plus 2 sash and 2 display windows, asymmetrical as documented.
- Reduce rear/inner-Ell openings to the documented ranked bays; remove or document the chimney.
- Strengthen concrete/stone sills and lintels and distinguish the brick/stone foundation.
- Regression/detail pass: sash rhythm regular, low-hip silhouette correct, no spire/statue-type error; no prior judged round.

## Independent re-judge (stage 5)

Independent re-judge (did not sculpt/fix). Stage-5 candidate/render/README/sculpt.py inspected against prior JUDGE.md evidence and fix instructions; geometry not edited. Triangular shards are a painter's-algorithm render artifact, not scored as geometry. Bar: mean>=3.5, none<3, footprint>=3.

| Category | Score /5 | Notes |
|---|---|---|
| Massing/roof | 3.5 | L two-wing massing, one-storey extension and low wide-overhang hips correct; rectangular volumes approximate footprint. |
| Openings/bays | 4.0 | 8 west upper bays with documented ground sequence and 6 south upper sash over 5 doors+2 sash+2 display now present; rear reduced to 7 ranked bays. |
| Features | 3.5 | Pilaster portico, assertive sills/lintels and distinguished foundation added; chimney removed. |
| Materials/color | 3.5 | Very-light-green painted brick with forest-green roof captures two-tone scheme. |
| Footprint fit | 4.0 | Exact-name point-in-footprint 366.9 m2; gym correctly excluded. |

Final scores: 3.5/4.0/3.5/3.5/4.0 = 3.70
Verdict: PASS
Largest discrepancy: Rectangular volumes only approximate the L footprint; trim contrast remains weak.
footprintProblem: partial

Specific fix instructions:
- No required fix for pass; optional refinement of largest discrepancy above.
- Regression/detail pass: documented rhythm/silhouette checked against prior round; no new spire/statue-type error introduced.
