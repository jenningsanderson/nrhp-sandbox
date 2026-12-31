---
nrhp_ref: '72000027'
name: Covell, William King, III, House
state: rhode-island
county: Newport
city: Newport
address: 72 Washington St.
gers_id: ead04efb-c400-4aff-b3b8-06ae0dcc3ad6
overture_version: 3
status: finished
lon: -71.3212555
lat: 41.4941278
eave_height_m: 8.6
total_height_m: 12.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/72000027.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/72000027.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/72000027
sculpt: sculpt.py
anchor:
  lon: -71.3212555
  lat: 41.4941278
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000011f5ccdc8dd451c01f1b37eb42bf444033ed516e91d451c06d5c5a6842bf44406e1fa80991d451c040f09d3d3cbf44404c2723788dd451c05eefa3bf3cbf444011f5ccdc8dd451c01f1b37eb42bf4440
  bbox:
  - -71.3213764
  - 41.4940259
  - -71.3211346
  - 41.4942297
publishable: true
held_reason: null
footprint_problem: too-big
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: 25de36fb-664c-408d-9080-a2646e955d7a
  judge_agent: 2451bb0c-8b43-4334-97e2-5a25c2c278dc
  fix_agent: 950b0bd7-32e3-490a-a831-62f2e515bbac
  rejudge_agent: 5fcb081e-f351-4db3-9cac-6c821e17e44b
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 72000027 — Covell, William King, III, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate (sha256 `570119e06574b8f1e94cff9c30c2b271ad4a0b9ac0dc6c872cb2098d8e7352c7`), verified standalone rerun exit 0.
Facade-facing `render.png` rendered with `pipeline/render_gltf_png.py` and
compared with nomination photos. **Sculptor only — awaiting independent
judge; no score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

Nomination: 1870 Fehmer & Emerson Villa Edna, 'two-and-one-half-story house, capped by an angular mansard roof flaring at the eaves, rests on a granite and brick foundation. Light strips of horizontal and vertical boarding... against the clapboarded walls' stick style; cubical main block broken by 'off-center, projecting, low mansard-roofed entrance tower' entrance in side of tower; 'wide, one-story piazza with a slightly pitched roof extends around three sides'; fenestration single/grouped large panes; 'bracketed dormers above the street facade which are provided with wooden railed balconies reminiscent of Swiss chalets'; basement full story at rear. Photo 1: elevated piazza Y-bracket posts/railing, mansard dormers, tower dormer balcony right, grouped windows. Main block inset within 20x23m footprint incl piazza.

## Match decision

Chosen ead04efb v3 score 40.0 point-in-footprint, area 376.6m2, 20.2x22.5m incl piazza; main block inset, footprint too-big for main block alone.
Chosen GERS ead04efb-c400-4aff-b3b8-06ae0dcc3ad6 (Overture version 3).
Anchor = footprint ring vertex-mean (-71.32125550, 41.49412777), never the NRHP point.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: explicit baseColorFactor every material, panelized
   walls/roofs, openings proud, dark coherent glazing; Two-and-a-half storeys: basement+piazza level, eave 8.6m, angular mansard to 12.6m; Overture h4.0 rejected.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering is a plain band, not modelled text. Held,
publishable false, awaiting independent judge.

## Stage 5 (judge fix)

angular flaring mansard with flat deck replaces hip read; entrance tower detailed (projecting bay, side entrance, stick strips, enlarged balcony dormer); piazza Y-brackets on three sides and stick-style strips on all facades; black chimney replaced by brick. Systemic: explicit baseColorFactor on every material, panelized walls/roofs (0.9 m), opening planes proud of walls, valid texture 'clapboard', invented plaques/black chimneys removed where present. `candidate.gltf` = `rounds/stage-5.gltf`, standalone `python sculpt.py` verified, facade render checked against nomination photos. Held, publishable false, awaiting independent re-judge; no score claimed.

## Stage 7 (re-judge fix)

true angular mansard, not a hip: two-slope profile (steep flared lower slope to 62% height, shallow upper slope to a flat deck with trim rim, flared eave cornice lip) on main block and entrance tower; dormers seated in the steep slope. Piazza scale cut: depth 2.8 m to 2.2 m on three sides, thinner brown deck; Y-bracket posts enlarged/thickened as convex arm+stem pieces with a second Y tier below the deck so the brackets read; basement band toned and flush. Bbox 20.1x19.8 m, height 12.90 m. Systemic: explicit baseColorFactor on every material, panelized walls/roofs (0.9 m, install_panelization), opening planes proud of walls, valid texture 'clapboard'. Standalone `python sculpt.py` verified (no arguments); `candidate.gltf` = `rounds/stage-7.gltf`, sha256 5d2c911064be2347687bc8ada7e680fa3266000d6630a31f4ddef3dc773f7b95; facade render (`render.png`) checked against nomination photos. Held, publishable false, awaiting independent re-judge; no score claimed. No GERS/footprint/anchor change.

## Stage 9 (re-judge fix)

piazza brackets legible, not shards: second dangling Y tier below the deck removed entirely; single-tier Y brackets under the piazza roof with short (1.1 m span), thick, proud brown-accent arms and stem at each column. Ground floor visible: piazza roof raised (outer edge 5.5 m to 6.05 m), piazza depth cut 2.2 m to 1.9 m, deck thinned, lower supports plain columns. Mansard deck clean: deck tiled in small roof quads with rim as edge strips only, no triangular deck plane. Bbox 19.7x19.0 m, height 12.90 m. Systemic: explicit baseColorFactor on every material, panelized walls/roofs (0.9 m, install_panelization), opening planes proud of walls, valid texture 'clapboard'. Standalone `python sculpt.py` verified (no arguments); `candidate.gltf` = `rounds/stage-9.gltf`, sha256 a9b3f8c8b9aa26ebda6e45bce8017ec4532c23670a6a05fbd4f9620d5265d682; facade render (`render.png`) and 8-azimuth sheet in cache-newport-5 checked against nomination photos/README evidence. Held, publishable false, awaiting independent re-judge; no score claimed. No GERS/footprint/anchor change.

## Judge reviews

# Judge — 72000027 Covell, William King, III, House

Independent judge (Newport N5), did not sculpt. Stage-3 candidate verified:
candidate.gltf sha256 matches rounds/stage-3.gltf (hash checked by judge).
README + nomination Section 7 text and photos in cache-newport-5 checked;
own facade + opposite z-buffer renders in cache-newport-5/judge-renders/
(72000027-facade.png, 72000027-opp.png), not sculptor render.png.

Final scores: massing 3.0, openings 3.0, features 3.0, materials 3.0, footprint 2.5, mean 2.90
Verdict: FAIL (pass bar mean>=3.5, none<3, footprint>=3)
Largest discrepancy: Angular mansard reads as a plain hip roof and entrance tower is a blank slab; piazza does not wrap three sides convincingly in facade view.
footprintProblem: too-big

## Identity / footprint
Identity plausible point-in (score 40, 72 Washington St) but footprint 20.2x22.5 m includes the piazza; main block inset. Too-big for main block alone, anchor unverified.

## Assessment
- Massing: 2.5-storey cubical block + off-centre tower + piazza present; height 13.4 m vs README 12.6 m; basement/piazza level present.
- Openings: grouped large-pane windows regular; dormers with railed balconies present (Swiss-chalet detail) but small.
- Features: piazza posts/railing thin, Y-brackets absent, stick-style light strips on clapboard absent, tower entrance in side not readable, black chimney invented/prominent.
- Materials: light clapboard/dark mansard plausible from photo; explicit colours, no blank material; 0 degenerate tris; light piazza deck shard at right.
- Footprint: too-big incl piazza, inset, fp 2.5.

## Fix list
1. Steepen/flare mansard planes with deck, enlarge dormer balconies; articulate entrance tower + side entrance.
2. Wrap piazza three sides with Y-bracket posts; add stick strips; verify/remove black chimney.

## Independent re-judge — stage-5

Independent re-judge (Newport N5, depth-2), did not sculpt or fix. Candidate = stage-5 verified in README and by hash.
Re-judge scores: massing 3.0, openings 3.5, features 3.0, materials 3.5, footprint 3.0, mean 3.20
Verdict: FAIL (pass bar mean>=3.5, none<3, footprint>=3)
Largest discrepancy: Angular mansard still reads as a plain hip/pyramid roof and the three-side piazza is an oversized flat dark slab dominating the block; Y-bracket posts do not read.
footprintProblem: too-big

- Candidate verified byte-identical to rounds/stage-5.gltf (sha256 5cd2200d36dd...), different from stage-3; bbox 21.0x21.1 m, height 13.0 m vs README 12.97 m; 0 degenerate tris.
- Own 4-azimuth z-buffer sheet cache-newport-5/rejudge-renders/72000027-sheet.png vs README Section 7/photo evidence.
- Entrance tower improved: projecting bay, side entrance, stick strips and enlarged balcony dormer read in street azimuths; dormer balconies (Swiss-chalet) present; black chimney replaced by small brick chimney; grouped large-pane windows regular.
- Mansard flare/deck and piazza Y-brackets remain weak at render scale; basement red band prominent. Too-big footprint incl. piazza, main block inset, FP 3.0.

## Independent re-judge — stage-7

Independent re-judge (Newport N5, depth-2), did not sculpt or fix. Candidate = stage-7 verified in README and by hash.
Re-judge scores: massing 3.5, openings 3.5, features 3.0, materials 3.5, footprint 3.0, mean 3.30
Verdict: FAIL (pass bar mean>=3.5, none<3, footprint>=3)
Largest discrepancy: Piazza Y-brackets now read as dangling white shards below the deck (second Y tier) and the dark piazza roof slab still dominates/obscures the ground floor on three sides; mansard deck shows a large triangular plane.
footprintProblem: too-big

- Candidate verified byte-identical to rounds/stage-7.gltf and README sha256 5d2c911064be..., different from stage-5; bbox 20.1x19.8 m, height 12.9 m = README; 0 degenerate tris.
- Own 8-azimuth facade z-buffer sheet cache-newport-5/rejudge-renders/72000027-stage7-sheet.png and facade crop 72000027-stage7-facade.png vs README Section 7/photo evidence.
- Mansard check PASS in massing: true two-slope angular mansard (steep flared lower slope, shallow upper slope, flat deck/rim) on main block and entrance tower, dormers seated in steep slope with Swiss-chalet balconies, grouped large-pane windows regular, basement band toned/flush.
- Piazza depth cut to 2.2 m helps scale but bracket execution is a regression in detail (complexity without legibility). Too-big footprint incl. piazza, main block inset, footprint 3.0.

## Independent re-judge — stage-9

Independent re-judge (Newport N5, depth-2), did not sculpt or fix. Candidate = stage-9 verified in README and by hash.
Re-judge scores: massing 3.5, openings 3.5, features 4.0, materials 3.5, footprint 3.0, mean 3.50
Verdict: PASS (pass bar mean>=3.5, none<3, footprint>=3)
Largest discrepancy: Dark piazza roof remains a heavy slab cutting across ground-floor window heads and stick-style strips are weak against pale walls; piazza-inclusive footprint is too big with main block inset.
footprintProblem: too-big

- Candidate verified byte-identical to rounds/stage-9.gltf and README sha256 a9b3f8c8b9aa...; bbox 19.7x19.0 m, height 12.90 m; 0 degenerate tris.
- Own 8-azimuth facade z-buffer sheet cache-newport-5/rejudge-renders/72000027-stage9-own-sheet.png vs README Section 7/photo evidence.
- Brackets/ground-floor check PASS: single-tier thick brown Y brackets at each piazza column read legibly (no dangling second tier/shards), raised/thinned piazza roof and reduced depth leave the ground floor and grouped windows visible, angular flaring mansard with clean flat deck, entrance tower and balcony dormers match Section 7/photo.
