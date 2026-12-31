---
nrhp_ref: '76001952'
name: Methodist Episcopal Church
state: wyoming
county: Johnson
city: Buffalo
address: Fort and N. Adams Sts.
gers_id: b1047798-37fa-4112-8f5f-454eb9e17d87
status: held
lon: -106.70089445
lat: 44.34849333333333
eave_height_m: 3.7
total_height_m: 12.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76001952.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76001952.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76001952
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues; merged footprint with later hall; split estimated
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -106.70089445
  lat: 44.34849333333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 1
  footprint_wkb_hex: 01030000000100000007000000509abcb7d8ac5ac0acae9eee972c4640790261a7d8ac5ac0b64ab0389c2c4640363575c3dbac5ac0fd3e2d509c2c46405a982abddbac5ac0566a51fa9d2c46405f6633e2ddac5ac0f761180b9e2c4640473b6ef8ddac5ac0949ae216982c4640509abcb7d8ac5ac0acae9eee972c4640
  bbox:
  - -106.701048
  - 44.3483866
  - -106.7007235
  - 44.3485731
publishable: false
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues; merged footprint with later hall; split estimated
---

# 76001952 - Methodist Episcopal Church

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 3 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photos. No generic generator, no photo textures. Index/county README are the
coordinator's; not touched here. Status: **PENDING-JUDGE**. Nomination
Text+Photos PDFs fetched cache-first sequentially from NPS pdfhost (no 429);
Mapillary not needed.

## Evidence (nomination Section 7 read; photos viewed)

Section 7 read; Photo 1 (south front) viewed, Photo 2 interior. 1898 frame church: main room 22x36 ft, lecture room 14x12 ft, 40 ft bell tower, stained glass installed 1916, lengthened 16 ft to north after 1923 fire, basement 1906, small choir room later. Photo: white clapboard, corner tower with shingled spire skirt, open belfry, steep shingled spire + finial, pointed-arch double door with transom, east cross-gable wing with triangular gable window, quatrefoil and two pointed stained windows, west gabled wing behind tower, notice board.

## Match decision

Named candidate b1047798-37fa-4112-8f5f-454eb9e17d87 'Methodist Episcopal Church' v1 accepted (exact name, 4.4 m, score 60.6) over top-scored unnamed e0879ec3 (point-in-footprint, 15.1x12.5 m rectangle NE of the named outline, likely a later education wing or duplicate-source footprint) by name + south-frontage convergence: named outline's straight 25.5 m south edge is the documented south front. footprintProblem: 430.8 m2 outline merges historic church with later hall/additions; church modelled in south portion (east main wing lengthened north, tower, west lecture wing, low north hall), split estimated - coordinator to record rejected candidate + footprintProblem. Anchor unverified.

## Stages

1. Massing: east main wing + south cross-gable, west lecture wing, low north hall, tower shaft/shingled skirt/belfry/spire. 2. Openings: pointed stained windows front/sides, triangular gable window, tower door/transom, belfry arches. 3. Materials/refinement: plinth bands, tower cornice, notice board, quatrefoil, steps, chimney. Candidate = stage 3, PENDING-JUDGE.

## Palette / heights

White clapboard, dark shingle roofs/spire, blue-grey stained glass. Eave 3.7 m, ridges 6.0-6.4 m, tower 12.2 m (documented 40 ft).

## Gaps

- Historic/addition split inside merged outline estimated; overlapping unnamed footprint e0879ec3 unresolved in Overture; triangular window approximated as pointed window.
- Anchor unverified (footprint ring vertex-mean).

## Stage 5 fix round (pending re-judge)

40 ft tower rebuilt in stacked order at the south-front corner: narrower shaft, cornice, flared shingled skirt, open belfry (dark void, corner posts, bell, arched openings), steep shingled spire and finial, total 12.2 m. Pointed-arch double door with transom centred in the tower base, steps retained. East cross-gable: true triangular gable window (trim backing + glass), four-lobe quatrefoil in the peak, two pointed stained windows, notice board retained. Later north hall lowered/subordinated; 22x36 ft main room + lecture room + north lengthening remain legible, split estimated and flagged; overlapping unnamed footprint still to resolve in the index (not silently). White clapboard/dark shingle/stained-glass palette kept; no siding noise added. Regression check: side window rhythm unchanged.

Candidate = stage 5 (`rounds/stage-5.gltf`, identical to `candidate.gltf`); render.png re-rendered from the nomination photo viewpoint. Awaiting independent re-judge; stage-3 HELD scores in JUDGE.md stand until then.

## Judge reviews

# Independent Judge — 76001952 Methodist Episcopal Church (stage 3)

Judge: independent, not sculptor, very critical. Evidence: nomination Section 7 + Photo 1 (south front) in NPS cache; stage-3 `render.png`. Triangulation/render artifacts not scored as geometry. Pass bar (SKILL.md): mean ≥3.5, no category <3, footprint ≥3.

| Category | Score /5 |
|---|---:|
| Massing/Roof | 2.5 |
| Openings/Bays | 3.0 |
| Features | 2.0 |
| Materials/Color | 3.5 |
| Footprint fit | 2.5 |
| **Mean** | **2.7** |

Verdict: HELD

## Largest discrepancy
The 40 ft bell tower — the identity feature — is squat and buried. Photo 1: tall corner tower with flared shingled skirt, open belfry with arched openings, steep shingled spire and finial, pointed-arch double door below. Render: a short white shaft capped by a broad pyramid, with a miniature belfry/spire poking out of the main roof behind it. Tower height/proportion, skirt flare and open belfry all fail, so the church does not read from the south front.

Identity flag: AT RISK — white clapboard + pointed windows say "church," but without the tall skirted tower/spire and the east cross-gable composition (triangular gable window, quatrefoil, two pointed stained windows) it is not recognizably this church.

## Fixes (numbered, in priority order)
1. Rebuild the tower to documented 40 ft: shaft, flared shingled skirt, open belfry (arched openings, visible bell void), steep shingled spire, finial — in that stacked order, at the south-front corner.
2. Centre the pointed-arch double door with transom in the tower base, with steps, as in Photo 1.
3. Fix the east cross-gable front: triangular window (not a pointed substitute), quatrefoil in the gable peak, two pointed stained-glass windows, notice board beside.
4. Subordinate the low north hall / later additions merged in the 431 m² footprint; keep the 22×36 ft main room + 14×12 ft lecture room + 16 ft north lengthening legible and flag the estimated split. Resolve the overlapping unnamed footprint in the index, not silently.
5. Keep white clapboard / dark shingle / stained-glass palette (currently the strongest aspect); add horizontal siding read if possible without noise.
6. Re-render from Photo 1 viewpoint (due south) for re-judge.

## Re-judge (stage 5)

Independent judge (not the sculptor/fixer), very critical. Evidence: SKILL.md judge loop, README, prior JUDGE.md, stage-5 `render.png`, `sculpt.py`, cached NPS Photo 1 / Section 7 summary. `candidate.gltf` verified byte-identical to `rounds/stage-5.gltf` (sha256 7d81ae8a...). Triangulation lines not scored; tower/roof proportions are geometry and are scored.

Identity flag: merged / complex-partial — exact-named church, but the 430.8 m2 outline merges historic church with later hall/additions, the historic/addition split is estimated, and the overlapping unnamed footprint remains unresolved in the index. This uncertainty is separate from component quality and prevents PASS.

| Category | Score /5 |
|---|---:|
| Massing | 3.0 |
| Openings | 3.5 |
| Features | 3.0 |
| Materials | 3.5 |
| Footprint | 2.5 |
| Mean | 3.1 |

Verdict: HELD

Pass-bar assessment: mean 3.1 < 3.5 fails; no category <3, but footprint 2.5 <3 also fails. Ship with honest quality noted.

## Largest remaining discrepancy
The 40 ft tower still does not dominate as in Photo 1: the documented tower is a tall white shaft largely covered by a huge flared shingled skirt rising to an open belfry and steep shingled spire. In the render the skirt is a small dark pyramid at roof level, the belfry/spire are comparatively miniature behind the east cross-gable roof, and the east roof mass overwhelms the tower. The blue pointed door/transom also reads as one oversized glazed panel rather than white double doors under a pointed transom.

Comparison vs stage 3 (mean 2.7, HELD): improved to 3.1, no material regression in openings/materials. Prior fixes: (1) tower rebuilt in stacked order to 12.2 m — partly addressed; order correct, skirt/belfry/spire proportions still wrong. (2) centred pointed double door/transom/steps — partly addressed; centred, but door colour/form wrong. (3) triangular window, quatrefoil, two stained windows, notice board — addressed, quatrefoil very small. (4) subordinate north hall / legible historic rooms / resolve overlap — hall lowered, but split estimated and overlap unresolved, not addressed for footprint. (5) palette kept — addressed. (6) south re-render — addressed.

Regression/detail check: side/front pointed-window rhythm remains regular; triangular window is a real improvement and not irregular complexity. Silhouette check fails on skirt flare, belfry openness/bell legibility, spire height relative to east gable, and finial scale. Chimney is plausible but should be evidence-checked; no signage beyond notice board.

Concrete next fixes: enlarge/flare the shingled skirt down over the tower shaft toward the door arch as in Photo 1, raise/widen open belfry with visible bell void and corner posts, steepen/enlarge spire+finial so tower clearly exceeds east ridge, make doors white with dark transom glazing only, enlarge quatrefoil panel, and resolve/flag merged footprint + overlapping candidate in index before any PASS.
