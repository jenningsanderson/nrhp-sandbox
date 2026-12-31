---
nrhp_ref: '73000494'
name: Mordington
state: delaware
county: kent
city: Frederica
address: S of Frederica on Canterbury Rd.
gers_id: 20d69d9f-9051-46eb-b106-ce055a49569c
overture_version: 4
status: finished
lon: -75.49380232499999
lat: 38.96866075
eave_height_m: 6.2
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73000494.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73000494.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73000494
anchor:
  lon: -75.49380232499999
  lat: 38.96866075
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000e62d0db29bdf52c0d7ce41e1fd7b43406fe6a1009bdf52c07429ae2afb7b43405e6adf3799df52c0615c6045fc7b43409f11b6e999df52c0c501f4fbfe7b4340e62d0db29bdf52c0d7ce41e1fd7b4340
  bbox:
  - -75.4938779
  - 38.9686025
  - -75.4937267
  - 38.968719
publishable: true
held_reason: null
footprint_problem: too-small
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: f3804ca2-0170-4b09-a59d-9a4747e89fc5
  judge_agent: 37271ca0-058a-44fd-9c37-490fed14bead
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 73000494 — Mordington

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

NPS Text Sec.7 + Photos p.1 (south front + east wing), p.3 (brick smokehouse, not modelled). 'two-and-a-half-story brick house block is extended by a lower frame and brick wing to the east... Flemish-bond brick... Wooden keystones in splayed brick lintels surmount each of the twelve-over-twelve windows. A three-brick-wide belt course surrounds the house... denticulated box cornice... west chimney enclosed within the brick wall... other end chimney, partially exposed'. Three-bay double-pile main block, oriented south.

## Match decision

Top candidate accepted: dist 0.1 m, score 39.9, 99.9 m2 rectangle 10.2x9.8 m = main block only. The rebuilt 50-ft east wing and smokehouse are NOT in the footprint and are not modelled (footprint problem: wing excluded). Identity confident by point proximity + double-pile size; no Overture name.
Chosen GERS 20d69d9f-9051-46eb-b106-ce055a49569c v4, score 39.9, dist 0.1 m,
area 99.9 m2, Overture height 5.145989418029785, name None,
evidence ['dist 0.1m']. NRHP point [-75.49380100199994, 38.96871013500004] (never the anchor).
Anchor = footprint ring vertex-mean (-75.49380232499999, 38.96866075), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   cornices/buttresses/chimneys/dormers/portico as documented.

Heights: eave 6.2 m, total 10.2 m. Eave 6.2 m (2.5 stories), ridge 9.4 m, chimney top 10.2 m from Photo p.1 proportions; Overture height 5.15 m is below eave+roof, not used.
Unseen elevations follow the documented bay rhythm; inferred divisions are
labelled in the sculpt.py docstring and match decision above.

## Stage 5 (fix round)
Judge HELD 3.1, largest discrepancy: documented rebuilt 50-ft lower east wing (Photo p.1, with dormers) entirely absent; footprint too-small (main block only). Fix: east wing modelled at documented scale — 15.2 m (50 ft, Sec.7) east from the main block beyond the footprint, lower light frame/siding walls distinct from the brick main block, steep dormered roof (3 regular south dormers), regular south/north windows, south door under an awning porch on posts, east gable ground+attic windows, all per Photo p.1. Related deductions: wooden keystones in splayed lintels (Sec.7) and white shutters added regularly across the main block's south front. Regression check: main-block 3-bay rhythm and silhouette unchanged, wing openings regular, no unevidenced complexity; smokehouse still not modelled, GERS/index unchanged (footprint still excludes the wing). Render viewed vs Photo p.1 (cache-K3); candidate == rounds/stage-5.gltf verified by cmp.

## Judge reviews

# Judge KJ5 — 73000494 Mordington
Final scores: 2.5/3.5/3.0/4.0/2.5 = 3.1
Verdict: HELD
Largest discrepancy: The documented rebuilt 50-ft lower east wing (prominent in Photo p.1 with dormers) is entirely absent.
footprintProblem: too-small
Justification: Massing/roof 2.5 — 2.5-storey double-pile brick main block and steep gable are right, but the house as documented/photographed is main block plus long east wing. Openings/bays 3.5 — three-bay south front, east-bay door with fanlight and 12/12-scale sash rhythm correct; shutters/keystone lintels missing and gable attic windows are inferred. Features 3.0 — belt course, cornice band, end chimneys and door pediment present but simplified. Materials/color 4.0 — Flemish-bond brick palette and dark roof plausible. Footprint fit 2.5 — model fills the 99.9 m2 rectangle exactly, but that footprint excludes the east wing and smokehouse, so it cannot represent the whole building. Regularity/silhouette: openings regular; silhouette missing the long low wing is decisive.
Identity: Confident for the main block — 0.1 m point distance and double-pile size — but the matched footprint is incomplete, not a wrong building.

## Re-judge stage 5 (KR3, separate judge, did not sculpt/fix)
Re-judge scores: 3.5/3.5/3.5/4.0/3.0 = 3.6
Verdict: PASS
Largest discrepancy: East wing extends beyond the too-small main-block-only footprint at documented 50-ft length, but its depth/placement is inferred from Photo p.1, and the brick smokehouse remains unmodelled.
footprintProblem: too-small
Justification: Stage-5 fix verified in render (candidate == stage-5): lower light-frame east wing with steep dormered roof (3 regular south dormers), awning porch on posts, south door and regular windows now present per Photo p.1/Sec.7, resolving prior largest discrepancy. Massing 3.5 — 2.5-storey double-pile brick block plus long low wing silhouette correct; wing depth/roof proportions approximate. Openings 3.5 — 3-bay south front regular, keystones/splayed lintels and white shutters added, wing openings regular, no regression. Features 3.5 — belt course, denticulated cornice band, end chimneys, pedimented fanlight door, dormers/awning. Materials 4.0 — Flemish-bond brick vs light siding wing distinction matches photo. Footprint 3.0 — main block fills 99.9 m2 rectangle exactly; wing honestly modelled beyond the excluding polygon at documented scale, so fit is acceptable though polygon remains too-small and anchor unverified. Identity: confident, 0.1 m point distance and double-pile size; incomplete footprint, not wrong building.
