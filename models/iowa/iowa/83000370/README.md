---
nrhp_ref: '83000370'
name: Lenox Township Church of the New Jersalem
state: iowa
county: Iowa
city: Norway
address: S of Norway
gers_id: c8b5113c-2269-43d0-8bd7-d71f9def9308
status: held
footprint_problem: none
held_reason: "independent re-judge (post-finalize candidate) mean 3.40 below pass bar / footprint fit 3.0; largest: two very narrow first-floor windows flanking the tower (nomination Section 7) are missing, bullseye disc renders spoked/clock-like, west chimney is blue-accent"
lon: -91.92869957
lat: 41.84729575
eave_height_m: 4.3
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83000370.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83000370.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83000370
quality:
  verdict: HELD
  score: 3.40
  mean: 3.40
  scores: {massing_roof: 3.5, openings_bays: 3.5, features: 3.5, materials_color: 3.5, footprint_fit: 3.0}
  footprint_fit: 3.0
  footprint_problem: none
  held_reason: "independent re-judge (post-finalize candidate) mean 3.40 below pass bar / footprint fit 3.0; largest: two very narrow first-floor windows flanking the tower (nomination Section 7) are missing, bullseye disc renders spoked/clock-like, west chimney is blue-accent"
  review_status: "independent re-judge (did not sculpt/fix), post-finalize candidate, 2027-01-01"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -91.92869957
  lat: 41.84729575
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 4
  footprint_wkb_hex: 0103000000010000000500000090c07a3771fb56c05396218e75ec44406125d52d71fb56c0e9bd8cbd72ec4440e5266a696efb56c0ddb3aed172ec44404a62a4726efb56c0478c43a275ec444090c07a3771fb56c05396218e75ec4440
  bbox:
  - -91.92878723144531
  - 41.84724807739258
  - -91.9286117553711
  - 41.84734344482422
publishable: false
---

# 83000370 - Lenox Township Church of the New Jersalem

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 5 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement), `stage-5.gltf` (same-agent review
fix round). Rendered with `pipeline/render_gltf_png.py` (`render.png`) and
compared with the nomination photos. No generic generator, no photo
textures. Index/county README are the coordinator's; not touched here.
Status: **HELD** pending independent judge (same-agent second pass mean
3.30, not an independent verdict). Nomination Text+Photos PDFs
digitized, read/viewed (cache-first in iowa nps-cache, paced sequential
fetch 2026-12-31, no 429); Mapillary not needed.

## Evidence (nomination Section 7 read; photos viewed)

40x28 ft (12.2x8.5 m) rectangular frame church, gable roof, projecting square bell tower 10x10 ft centered on east end, entrance east, clapboard, bullseye window with rounded hood above entrance (later filled), tower recessed upper stage capped by concave hip roof, paired round-arch louvered belfry windows separated by mullions each side, broad curved arches over entrance and ground windows, two-light transom, four narrow double-hung windows symmetrically on each side (photo north elevation), west interior brick chimney between two attic windows, cement steps. Photos: east elevation, east+south, east+north.

## Match decision / footprintProblem

Footprint 14.2x9.5 m E-W rectangle includes nave+tower projection, ~1 m ML width inflation vs 12.2x8.5 m nave; axis/entrance east converge. footprintProblem: none (close enough to build on). Anchor = footprint ring vertex-mean
(-91.92869957, 41.84729575), unverified; placement never
uses the NRHP locator point. Coordinator to update index status/anchor/
footprintProblem from this README (index not touched here).

## Stages

1. Massing: footprint-locked volumes, roof forms, towers/porches/bays as evidenced.
2. Openings/features: doors/windows/bays/dormers at nomination bay counts, regular strip-built sash (no bowtie/X).
3. Materials/refinement: bands, coursing/clapboard lines, brackets, sign/date/emblem ticks, foundation.
5. Fix round after same-agent second-pass review vs photos: Rounded hood over bullseye + tower corner boards.

## Palette / heights

Wall [0.92, 0.9, 0.84, 1], roof [0.35, 0.33, 0.3, 1], accent [0.3, 0.38, 0.42, 1], texture
clapboard. Eave 4.3 m, total 11.2 m (nomination
dimensions where given, else photo proportion).

## Gaps

- Largest discrepancy (same-agent): Tower cap reads pyramid not concave hip; bullseye square; side sash oversize.
- Interior, unseen elevations (labelled undocumented where photos do not
  cover them), and fine ornament are simplified; no photo textures.
- Independent judge not yet run: status remains **HELD**, scores above are
  same-agent and must not be read as independent.

## Same-agent second pass (2026-12-31, sculptor - NOT independent)

Scores: massing/roof 3.5, openings/bays 3.0, features
3.5, materials/color 3.5, footprint fit 3.0; mean
3.30. Verdict **HELD** pending independent judge.
footprint_problem: none. Largest discrepancy: Tower cap reads pyramid not concave hip; bullseye square; side sash oversize. Stage-5 fix:
Rounded hood over bullseye + tower corner boards. Regression/detail check: regular windows/bay rhythm retained, no
bowtie/X openings, silhouette details checked against nomination text +
NPS photos. Full text in `JUDGE.md`. Candidate sha256 at README write:
`98bac0ad58f12dc90903ce2f1b6c6c0ff15187bc8820bef1d41b5c9b0b4ded3c`.

## Independent Re-Judge — post-finalize candidate

Independent judge (did not sculpt/fix this building), 2027-01-01. Wave-3
finalize found sculpt.py edited after the last judged stage; this re-judge
scores the current candidate only. Candidate verification: candidate.gltf
md5 0e50871a4d51856001951be8dc9af7fe (rounds/stage-7.gltf) — identical to the last saved rounds stage. render.png was stale (2027-01-01 02:39 UTC, before sculpt.py 02:56 UTC); rendered fresh in-dir from candidate.gltf with pipeline/render_gltf_png.py and viewed.
Evidence: NPS nomination text+photos cache-first in iowa-2026-12-31/nps-cache (83000370-text.pdf/-photos.pdf, no fetch); Section 7 read (40x28 ft frame church, 10x10 ft east tower, bullseye with rounded hood, paired belfry arches, four side windows, two narrow windows flanking tower, west chimney) and photo p.1 viewed. README/sculpt.py read. Pass = mean >= 3.5, no
category < 3, footprint fit >= 3.

- massing/roof: 3.5
- openings/bays: 3.5
- features: 3.5
- materials/color: 3.5
- footprint fit: 3.0
- mean: 3.40
- verdict: HELD
- footprint_problem: none

Largest discrepancy: Two very narrow (2/2) first-floor windows flanking the front bell tower, stated in nomination Section 7, are missing (front gable walls blank); filled bullseye now round/pale with hood ticks but renders spoked/clock-like; west chimney renders blue-accent rather than brick.

Regression/detail pass: Stage-7 vs judged stage 5: bullseye round filled disc with rounded hood, paired white doors under broad dark segmental-arch transom (triangular infill gone), two-stage concave-hip tower cap, narrower side sash; four side windows regular/symmetric, paired louvered belfry arches retained, no irregular overlap. Missing flanking windows are an omission, not a regression.

Fix next round: Add the two narrow windows flanking the tower, plain the bullseye disc (remove spoke read), recolor chimney brick; then independent re-judge. Ship everything with quality noted; iterate up
to 10 rounds while improving.
