---
nrhp_ref: '71000026'
name: Shiloh Church
state: rhode-island
county: Newport
city: Newport
address: 25 School St.
gers_id: f5792b4b-5213-4a5a-b171-5b68b2aa8828
overture_version: 4
status: held
lon: -71.3119438
lat: 41.4882761
eave_height_m: 4.8
total_height_m: 11.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/71000026.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/71000026.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/71000026
sculpt: sculpt.py
anchor:
  lon: -71.3119438
  lat: 41.4882761
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000291a10c6f4d351c0fac962ac80be44402268716bf7d351c0e2e3b8f880be444028846973f7d351c029f2da5b80be4440a55d96c0f7d351c08f2d156580be4440bdb66dcef7d351c030b54a557fbe4440757dd580f7d351c06039e74c7fbe4440289b7285f7d351c0e964a9f57ebe44402f4d11e0f4d351c0014b53a97ebe4440291a10c6f4d351c0fac962ac80be4440
  bbox:
  - -71.3119999
  - 41.4882404
  - -71.3118148
  - 41.4883109
publishable: false
held_reason: provisional named reassignment rejecting point-in candidate 60m north;
  annex separate footprint; identity provisional
footprint_problem: unsure-match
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
  held_reason: provisional named reassignment rejecting point-in candidate 60m north;
    annex separate footprint; identity provisional
  sculptor_agent: 25de36fb-664c-408d-9080-a2646e955d7a
  judge_agent: 2451bb0c-8b43-4334-97e2-5a25c2c278dc
  fix_agent: 950b0bd7-32e3-490a-a831-62f2e515bbac
  rejudge_agent: 5fcb081e-f351-4db3-9cac-6c821e17e44b
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 71000026 — Shiloh Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate (sha256 `80bc7c44a551a96441118893b8890a9d3d9a67645ac9c2bf903a8ff101902c33`), verified standalone rerun exit 0.
Facade-facing `render.png` rendered with `pipeline/render_gltf_png.py` and
compared with nomination photos. **Sculptor only — awaiting independent
judge; no score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

Nomination: 'stands at the south-west corner of Mary and School Streets'; school house '40 ft. long and 28 ft. wide; a tower of eight ft. square, rising out of the body of the building at the east end, eight ft. above the roof'; 'two arched windows at the west end ... and three such windows on each side'; 'rectangular Georgian structure, gable-end to the street', fieldstone foundation, granite stoop, shingle/clapboard, stained glass in arched windows; 'short tower over the entrance has a boldly projecting classical cornice. Above it the octagonal cupola or belfry has open arches between slender, plain supports... concave umbrella roof with a turned, ball-capped finial'; 1884 annex on south side, greater height, 'adjoined parallel rectangle of two storeys carrying a third floor within a decked mansard roof with bracketted cornice', garrison overhang, central three-window angular bay/oriel at front second floor, paired dormer at mansard front. Photo 1 confirms all: white clapboard, east gable entrance with flanking arched windows and large arched window above, 3 arched north windows, mansard annex left/south.

## Match decision

REASSIGNED from pool, provisional: top point-in-footprint candidate 8d6089af (score 90.0) REJECTED - it lies ~60m north of the named building; chosen f5792b4b v4 named 'Shiloh Church' (name-sim 1.00, score 25.0 in match file, area 96.2m2, 15.4x7.8m) whose centroid (-71.311904,41.488276) matches published exact location 41.488276,-71.311904 and the Mary/School corner in the nomination. Annex is a separate adjacent footprint immediately south (modelled in place, not the GERS footprint).
Chosen GERS f5792b4b-5213-4a5a-b171-5b68b2aa8828 (Overture version 4).
Anchor = footprint ring vertex-mean (-71.31194384, 41.48827611), never the NRHP point.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: explicit baseColorFactor every material, panelized
   walls/roofs, openings proud, dark coherent glazing; Church eave 4.8m/ridge 7.2m, tower+belfry to 11.8m from photo proportions; annex mansard taller than church per text.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering is a plain band, not modelled text. Held,
publishable false, awaiting independent judge.

## Stage 5 (judge fix)

annex rebuilt as subordinate decked mansard (steep slopes, flat deck, bracketted cornice, garrison overhang, enlarged paired dormers); belfry arches open between slender supports with recessed louvred core and concave umbrella roof profile; church plan reconciled to documented 40x28 ft; invented door plaque and black chimney removed. Systemic: explicit baseColorFactor on every material, panelized walls/roofs (0.9 m), opening planes proud of walls, valid texture 'clapboard', invented plaques/black chimneys removed where present. `candidate.gltf` = `rounds/stage-5.gltf`, standalone `python sculpt.py` verified, facade render checked against nomination photos. Held, publishable false, awaiting independent re-judge; no score claimed.

## Stage 7 (re-judge fix)

annex made subordinate: plan shrunk 9.7x6.2 m to 8.0x5.2 m, east face set back 2.4 m behind the church front, deck lowered 8.35 m to 7.55 m (above church ridge 7.2 m, well below belfry 11.8 m); flat deck now reads via a trim deck rim, bracketted cornice/belt bands proud, paired east dormers (plus south dormer) enlarged, aligned and dark-glazed so they are coherent, not shards; oriel shrunk. Bbox 13.6x15.1 m, height 11.80 m. 20 degenerate tris remain from the shared arch-outline helper (duplicate spring point), pre-existing, outside this building's script. Systemic: explicit baseColorFactor on every material, panelized walls/roofs (0.9 m, install_panelization), opening planes proud of walls, valid texture 'clapboard'. Standalone `python sculpt.py` verified (no arguments); `candidate.gltf` = `rounds/stage-7.gltf`, sha256 ebb5e5ba87cf3a65c21c71074f1a1a23610601f500a2571920621da9d34fdae3; facade render (`render.png`) checked against nomination photos. Held, publishable false, awaiting independent re-judge; no score claimed. No GERS/footprint/anchor change.

## Stage 9 (re-judge fix)

annex subordinate from south/west as well as east: plan shrunk to 7.2x4.45 m, east face set back 3.2 m behind the church front, south face pulled in to -9.0 m, deck lowered to 7.05 m (below church ridge 7.2 m, well below belfry 11.8 m), cornice at 5.15 m, oriel/dormers rescaled to match, west face fenestrated with proud dark openings (not a blank slab). Mansard deck planes clean: deck tiled in small roof quads with no overlapping trim rim slab, so no intersecting triangular deck planes. Bbox 13.6x14.4 m, height 11.80 m. 20 degenerate tris remain from the shared arch-outline helper, pre-existing. Systemic: explicit baseColorFactor on every material, panelized walls/roofs (0.9 m, install_panelization), opening planes proud of walls, valid texture 'clapboard'. Standalone `python sculpt.py` verified (no arguments); `candidate.gltf` = `rounds/stage-9.gltf`, sha256 c6f3e1719425a3c21f11a2c4a0a309e7f98586037e0a6579086b9e42795248c6; facade render (`render.png`) and 8-azimuth sheet in cache-newport-5 checked against nomination photos/README evidence. Held, publishable false, awaiting independent re-judge; no score claimed. No GERS/footprint/anchor change.

## Judge reviews

# Judge — 71000026 Shiloh Church

Independent judge (Newport N5), did not sculpt. Stage-3 candidate verified:
candidate.gltf sha256 matches rounds/stage-3.gltf (hash checked by judge).
README + nomination Section 7 text and photos in cache-newport-5 checked;
own facade + opposite z-buffer renders in cache-newport-5/judge-renders/
(71000026-facade.png, 71000026-opp.png), not sculptor render.png.

Final scores: massing 3.0, openings 3.5, features 3.0, materials 3.5, footprint 3.0, mean 3.20
Verdict: FAIL (pass bar mean>=3.5, none<3, footprint>=3)
Largest discrepancy: 1884 annex dominates and reads as a large plain gabled/hipped block, not the documented decked-mansard parallel rectangle of greater-but-subordinate height; its roof form is the signature error.
footprintProblem: one-of-several

## Identity / footprint
REASSIGNMENT ACCEPTED, provisional. Rejecting the score-90 point-in candidate ~60 m north is justified: chosen f5792b4b is named 'Shiloh Church', centroid matches published exact location and the Mary/School SW corner in Section 7. But the 1884 annex is a separate adjacent footprint modelled in place, so this is one-of-several and the anchor stays unverified; the GERS footprint alone (15.4x7.8 m) is also longer/narrower than the documented 40x28 ft (12.2x8.5 m) schoolhouse.

## Assessment
- Massing: church gable-end, east tower and annex present, but annex volume/roof overwhelm the church vs photo 1; bbox 15.1x16.3 m, height 12.25 m vs README total 11.8 m.
- Openings: east arched window + flanking arched windows and 3 arched side windows correct; annex oriel (3 windows) present, paired mansard dormer tiny/shard-like.
- Features: octagonal belfry with ball finial present but arches are solid dark panels and umbrella roof is a plain cone, not concave/open between slender supports; classical cornice only a slab.
- Materials: white clapboard/dark roof plausible from photo; all materials explicit baseColorFactor, no blank-white material; 20 degenerate tris; light door plaque is invented lettering band.
- Footprint: named reassignment sound, annex separate footprint = one-of-several, fp capped at 3.

## Fix list
1. Rebuild annex as decked mansard (steep lower slope + flat deck, bracketted cornice, garrison overhang) at subordinate scale; enlarge paired dormer.
2. Open the belfry arches between slender supports; concave umbrella roof.
3. Reconcile church plan to 40x28 ft within footprint; remove degenerate tris/door plaque.

## Independent re-judge — stage-5

Independent re-judge (Newport N5, depth-2), did not sculpt or fix. Candidate = stage-5 verified in README and by hash.
Re-judge scores: massing 3.0, openings 3.5, features 3.5, materials 3.5, footprint 3.0, mean 3.30
Verdict: FAIL (pass bar mean>=3.5, none<3, footprint>=3)
Largest discrepancy: 1884 annex still overwhelms the church: its steep mansard mass is much wider/taller in render than the documented greater-but-subordinate parallel rectangle, flat deck and bracketted cornice barely read, and paired dormers are white shards.
footprintProblem: unsure-match

- Candidate verified byte-identical to rounds/stage-5.gltf (sha256 fc889f60900b...), different from stage-3; bbox 13.6x16.1 m, height 11.8 m = README; 20 degenerate tris remain.
- Own 4-azimuth z-buffer sheet cache-newport-5/rejudge-renders/71000026-sheet.png vs README Section 7/photo evidence (no nomination cache present in hidden_files; evidence taken from README quotations).
- Belfry improved: open arches between slender supports, recessed dark core, concave umbrella disc and finial now read; east arched window/flanking windows and 3 arched side windows correct; invented plaque/black chimney gone.
- Annex mansard steep slope + dormers present and garrison/belt bands visible, but annex dominates every azimuth and dormer/oriel glazing shards; white clapboard/dark roof plausible, explicit colours. Footprint identity unsure-match per re-judge brief (named reassignment, annex separate), FP capped 3.0.

## Independent re-judge — stage-7

Independent re-judge (Newport N5, depth-2), did not sculpt or fix. Candidate = stage-7 verified in README and by hash.
Re-judge scores: massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint 3.0, mean 3.40
Verdict: FAIL (pass bar mean>=3.5, none<3, footprint>=3)
Largest discrepancy: Annex is now subordinate from the east/church front but still dominates south/west azimuths, and its mansard deck shows intersecting triangular planes; identity remains a named reassignment with the annex on a separate footprint.
footprintProblem: unsure-match

- Candidate verified byte-identical to rounds/stage-7.gltf and to the README stage-7 sha256 ebb5e5ba87cf..., different from stage-5; bbox 13.6x15.1 m, height 11.8 m = README; 20 degenerate tris remain.
- Own 8-azimuth facade z-buffer sheet cache-newport-5/rejudge-renders/71000026-stage7-sheet.png vs README Section 7/photo evidence.
- Annex subordinate check PASS from facade (az90): plan shrunk/set back 2.4 m, deck 7.55 m below belfry 11.8 m, paired dark-glazed dormers coherent (not shards), bracketted cornice/belt bands and oriel present; church east gable, flanking + large arched windows, 3 arched side windows, open belfry arches, umbrella roof/finial all read.
- White clapboard/dark roof plausible. Unsure-match caps footprint at 3.0 (named reassignment, annex separate footprint) despite README front-matter one-of-several.

## Independent re-judge — stage-9

Independent re-judge (Newport N5, depth-2), did not sculpt or fix. Candidate = stage-9 verified in README and by hash.
Re-judge scores: massing 3.5, openings 3.5, features 4.0, materials 3.5, footprint 3.0, mean 3.50
Verdict: PASS (pass bar mean>=3.5, none<3, footprint>=3)
Largest discrepancy: Annex is now subordinate in plan/setback with a clean flat mansard deck, but its deck below the church ridge sits uneasily with the nomination's greater-height annex; white clapboard remains flat and annex dormer/oriel glazing is coarse.
footprintProblem: unsure

- Candidate verified byte-identical to rounds/stage-9.gltf and README sha256 c6f3e1719425...; bbox 13.6x14.4 m, height 11.80 m; 20 pre-existing degenerate tris.
- Own 8-azimuth facade z-buffer sheet cache-newport-5/rejudge-renders/71000026-stage9-own-sheet.png vs README Section 7/photo evidence.
- Annex subordinate/deck check PASS with caveat: east face set back, south/west bulk reduced, deck 7.05 m below ridge 7.2 m and well below belfry, flat deck reads clean with paired dormers/oriel and fenestrated west face, no intersecting deck triangles. East gable, flanking/upper arched windows, 3 side arches, open belfry on slender supports and umbrella roof match Section 7/photo evidence.
