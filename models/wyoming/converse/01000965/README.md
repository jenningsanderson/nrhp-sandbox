---
nrhp_ref: 01000965
name: Officer's Club, Douglas Prisoner of War
state: wyoming
county: Converse
city: Douglas
address: 115 S. Riverbend Dr.
gers_id: 2af8f854-e227-4f19-9e5d-8bb6cb634ca2
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues; reassigned footprint, anchor unverified; documented 37ft block
  placed inside broader outline
lon: -105.4060678
lat: 42.7587495
eave_height_m: 3.4
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01000965.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01000965.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01000965
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues; reassigned footprint, anchor unverified; documented 37ft
    block placed inside broader outline
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -105.4060678
  lat: 42.7587495
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 0103000000010000000900000080338c16fb595ac0a6f10baf246145402b2c5d66fd595ac0297403aa24614540d82d0263fd595ac0d14e17732161454078f41a16fe595ac0a7cf69712161454066b73b10fe595ac0bcdc71d41b6145406c1beb87fd595ac0519c48d51b614540e47cfb84fd595ac04199ebd9186145409159620afb595ac053d6cadf1861454080338c16fb595ac0a6f10baf24614540
publishable: false
---

# 01000965 - Officer's Club, Douglas Prisoner of War

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 5 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix round,
hash-identical to candidate). Rendered from SW photo viewpoint (south front +
west porch) to `render.png`. No generic generator, no photo
textures. Index/county README are the coordinator's; not touched here.
Status: **HELD stage 3 (mean 2.9) / stage 5 PENDING-REJUDGE**.

## Evidence

Section 7 + Photos PDF viewed: 1943, 1-storey rectangular 37x132 ft wood-frame on concrete pad/footers, 1980s stucco over asbestos shingles, asphalt-shingle gable roof, enclosed west porch with window banks (most stuccoed over), tall brick chimney far NE roof, north kitchen door, south exit with shed roof + concrete steps, numerous single/paired 6/6 wood windows; south gable front with IOOF sign in photos.

## Match decision

REASSIGNED: matches-file NRHP point candidates (310 m2 at 10.9 m, 316 m2 at 21.6 m) are too short/square for 37x132 ft and lack west porch; named Overture footprint 'Officer's Club' 2af8f854 213.8 m north accepted on name+address (115 S Riverbend Dr in photo captions)+dimensions: outline 39.9 m long = 132 ft, main width 12.4 m vs 37 ft (11.3 m) plus west porch projection exactly where Section 7 places it. **footprintProblem: too-big, reassigned; anchor unverified.** Stage 5 width
resolution: main block narrowed from 12.35 m to documented 37 ft = 11.28 m
(u -1.9..9.38; west wall on the footprint's north-segment line u=-1.92, east
wall inset ~0.35 m from outline for eave/digitisation; length 39.85 m vs
132 ft = 40.23 m). West porch then projects 3.45 m within the footprint's
15.2 m total width, i.e. total = 37 ft main + ~11 ft porch + eave allowance.
The footprint outline itself remains broader than the documented main block
and the identity remains reassigned, so too-big/reassigned flags stand.

## Stages

1. Massing/roof form rooted in the Overture footprint.
2. Openings/features per evidence above.
3. Materials/refinement (trim, bands, parapet/coping, surface courses).
   Independent judge: HELD, mean 2.9 (Massing 3.5, Openings 2.5, Features 3.0,
   Materials 3.0, Footprint 2.5); largest discrepancy = main block 12.35 m
   wide vs documented 37 ft, total ~15.2 m with porch.
5. Fix round addressing judge fixes 1-4: main block narrowed to 11.28 m
   (see Match decision), porch banks mostly stuccoed over (wall-filled
   outlines, 2 open west lights + 1 north-end retained), paired 6/6 windows
   on east/west long sides, louvered gable vents replacing gable windows,
   IOOF sign board with letter blocks, concrete-coloured base, unevidenced
   eave brackets removed, ridge cap, chimney corbel course. Candidate =
   stage 5, PENDING-REJUDGE. Regression/detail check: window rhythm regular
   paired singles, no irregular openings; vent/sign/chimney/hood silhouettes
   checked against photos; no unevidenced complexity (brackets removed).

## Palette / heights

1-storey club, eave 3.4 m, gable ridge 5.6 m from photos (Overture ML height 3.34 m approx eave).

## Gaps

Stucco colour pale assumed from B/W photos; exact window count/positions along long sides approximated from photos; which porch lights remain open is estimated (Section 7: most stuccoed over); IOOF lettering is plain blocks; murals interior not modelled. footprintProblem: too-big (outline 15.2 m total vs 37 ft main + porch), reassigned identity, anchor unverified.

## Judge reviews

# 01000965 Officer's Club, Douglas Prisoner of War — Stage 3 Judge

Independent judge (not the sculptor), critical review against cached nomination Section 7 and photos, README, render.png, and sculpt.py. `candidate.gltf` verified byte-identical to `rounds/stage-3.gltf` (sha256 e4b470f7665e9873f062deb2a5eb6aacffbb2e49b153b0fac0041cb32cc14f52).

## Evidence summary
1943 one-storey wood-frame club, 37 x 132 ft, concrete pad/footers, 1980s stucco over asbestos shingles, asphalt-shingle gable roof, enclosed west porch with window banks (most stuccoed over), tall brick chimney at far northeast roof, north kitchen door, south exit with shed roof and concrete steps, numerous single/paired 6/6 wood windows, south gable IOOF sign. Match was reassigned 213.8 m from NRHP-point candidates to a named Overture footprint on name/address/dimensions; anchor unverified.

Identity flag: reassigned
footprintProblem: too-big

| Category | Score |
|---|---:|
| Massing | 3.5 |
| Openings | 2.5 |
| Features | 3.0 |
| Materials | 3.0 |
| Footprint | 2.5 |
| Mean | 2.9 |

Verdict: HELD

Pass-bar assessment: fails — mean 2.9 < 3.5, Openings and Footprint < 3. A reassigned identity must not be passed on component appearance. Ship with honest quality noted; iterate.

## Largest discrepancy
Width: Section 7 gives 37 ft (11.3 m) for the building, but the modelled main block alone is 12.35 m wide and the west porch extends total width to about 15.2 m. Either the reassigned footprint includes more than the documented building-plus-porch or the porch/main split is wrong; the long low silhouette is therefore materially too broad despite correct 39.9 m length.

## Other discrepancies
- Porch window banks are shown as five large open windows, whereas Section 7 says most porch windows were stuccoed over; paired 6/6 sash character and exact long-side counts/positions are approximated as uniform dark openings.
- South/north gable vents are modelled as ordinary windows; IOOF lettering is only a trim block.
- Red-brown base band contradicts concrete pad/footers; pale stucco colour is assumed from B/W photos.
- Eave brackets are added without nomination/photo evidence — complexity without evidence.
- Chimney position/height reads well, but roof is a plain gable with no shingle/ridge detail.

## Fixes
1. Resolve reassigned footprint width against 37 ft dimension and porch projection with imagery/measurement; narrow main block or document what extra width represents before any pass.
2. Stucco over most porch bank windows, retaining only documented open lights; model single vs paired 6/6 windows at photo positions.
3. Replace gable windows with louvered vents, concrete-coloured base, and remove unevidenced eave brackets.
4. Re-render from south-front and west-side photo viewpoints for re-judge.

## Re-judge (stage 5)

Independent critical re-judge (not the sculptor/fixer), against README evidence summary, stage-3 judge above, `render.png` (SW, south front + west porch), and `sculpt.py` geometry. `candidate.gltf` verified byte-identical to `rounds/stage-5.gltf` (sha256 e28803352c2803baea2a09a373ed1c406fa71b6fce6cf13008c13b7e7853b972). No NPS fetch needed; cached evidence sufficient.

Identity flag: reassigned
footprintProblem: too-big

The stage-5 width resolution is arithmetically sound for the model (main block u -1.9..9.38 = 11.28 m = documented 37 ft; length 39.85 m vs 132 ft = 40.23 m; porch projects 3.45 m west, total modelled width 14.73 m), but it does not resolve the underlying identity/footprint question: the accepted named footprint was reassigned 213.8 m from the NRHP-point candidates, its outline is about 15.2 m wide overall, and the anchor is unverified. A reassigned identity with a too-big outline must not be passed on component appearance.

| Category | Score |
|---|---:|
| Massing | 3.5 |
| Openings | 3.0 |
| Features | 3.5 |
| Materials | 3.0 |
| Footprint | 2.5 |
| Mean | 3.1 |

Verdict: HELD

Pass-bar assessment: fails — mean 3.1 < 3.5 and Footprint 2.5 < 3, with identity reassigned/unresolved. Ship with honest quality noted; iterate.

## Largest remaining discrepancy
Unresolved reassigned/too-big footprint identity: narrowing the modelled main block to the documented 37 ft makes the building dimensions right, but the model now sits inside a broader reassigned outline whose extra width (porch + eave/digitisation allowance) is asserted, not independently verified against imagery or a surveyed outline, and the anchor remains unverified. Until that is confirmed, completeness/identity — not component detail — is the blocker.

Improved vs stage 3 (mean 2.9 -> 3.1), per-fix:
1. Footprint width — improved in model dimensions (12.35 m main block narrowed to documented 11.28 m, west wall on the footprint north-segment line), but not resolved as identity evidence; too-big/reassigned flags correctly stand.
2. Porch banks / paired windows — improved: most porch bank lights are wall-filled/stuccoed with only two open west lights and one north-end light retained, and long sides use regular paired narrow lights; however the stuccoed outlines still read as window panels in the render, which open lights remain is estimated, 6/6 subdivision does not read, and exact counts/positions remain approximated.
3. Vents/base/brackets — improved: louvered gable vents replace gable windows, IOOF sign board with letter blocks is present under the south vent, base is pale concrete-coloured, unevidenced eave brackets are removed (south hood brackets remain, claimed from photo), ridge cap and chimney corbel course added.
4. Re-render — done from SW photo viewpoint; east long side and north kitchen door rest on `sculpt.py`, not this render.

Regression/detail check: window rhythm is regular paired/single with no irregular or over-complicated openings; vent, sign, chimney, south hood/steps silhouettes match the cited photos/Section 7, with the tall NE chimney retained. No new unevidenced complexity; openings render maroon from the brick accent and pale stucco colour remains assumed from B/W photos, capping Materials/Openings.

Next fixes:
1. Independently verify the reassigned footprint identity, total width and anchor against current imagery/measurement (no OSM Overpass), or document what the extra outline width represents; do not pass before this.
2. Make stuccoed-over porch lights read as wall (suppress panel outlines), verify which lights remain open and long-side window counts/positions from photos, and add 6/6 subdivision or darken glass separately from brick accent.
3. Render east/north views for re-judge; verify stucco colour from a colour source if available.
