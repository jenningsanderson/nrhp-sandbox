---
nrhp_ref: '82000404'
name: Wilson, Asa, House
state: iowa
county: Davis
city: Bloomfield
address: 207 S. Washington
gers_id: c8472bc2-91b2-4ce2-8164-0adcc2b28933
status: held
held_reason: "Stacked west porches with columns/rails/brackets verified in opposite view; shutters, long windows, hipped roof and rear appendage legible. Held on fit: house portion only at south end of 42.1m merged strip, split/position unverified."
footprint_problem: too-big
lon: -92.41294218
lat: 40.75035730
eave_height_m: 7.3
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000404.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000404.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000404
quality:
  verdict: HELD
  mean: 3.30
  scores: {massing_roof: 3.5, openings_bays: 3.5, features: 3.5, materials_color: 3.5, footprint_fit: 2.5}
  footprint_problem: too-big
  held_reason: "Stacked west porches with columns/rails/brackets verified in opposite view; shutters, long windows, hipped roof and rear appendage legible. Held on fit: house portion only at south end of 42.1m merged strip, split/position unverified."
  review_status: "independent re-judge stage 5 (did not sculpt/fix), 2026-12-31; see Independent Re-Judge section"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -92.41294218
  lat: 40.75035730
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 1
  footprint_wkb_hex: 010300000001000000060000006f9d7fbb6c1a57c0f2e379ba046044405d4997a36c1a57c0ce6cfc2e11604440c89a91416e1a57c0216b573211604440fd3a26416e1a57c00aed41ad0e604440e50f61576e1a57c098e02fc1046044406f9d7fbb6c1a57c0f2e379ba04604440
publishable: false
---

# 82000404 - Wilson, Asa, House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; clean final script, no stage parameter). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with nomination
photos/drawings where digitized. No generic generator, no photo textures.
Index/county README are the coordinator's; not touched here. Status: **held, stage-5 fix done, pending re-judge** (stage-3 judge scores in
front matter/JUDGE.md; no re-judge scores claimed).

## Evidence (nomination Section 7 read; photos/drawings viewed)

By 1884; vernacular Italianate two-storey frame/clapboard house converted to law office; boxlike shape, hipped roof, stacked (two-storey) front porches, brackets at corners and over second-storey porch columns, transomed doors, long 2/2 windows; slender fluted porch columns with bull's-eye bosses/dentils at capitals matching cornice; one-storey rear appendage (probably original kitchen) with hipped roof; front chimney replaced in original location; sandstone foundation replaced. Photos: front (west) two-tier porch full width, door left + tall window right each floor, shutters; north side long elevation; rear appendage east.

## Match decision / footprintProblem

Index GERS c8472bc2 (OSM commercial, 3.9 m, 348.5 m2) outline 8.8x42.1 m is a merged strip along S. Washington, far longer than the boxlike house: too-big. House-sized southern portion modelled at strip's south end nearest NRHP point (point sits just south of strip, suggesting split/merged row); west-side candidate c0817b70 rejected - photos show front facing west, house east of street. Anchor full-ring vertex-mean, unverified; split line estimated.

footprint_problem: **too-big**

## Stages

1. Massing: Boxlike Italianate 2-storey clapboard, hip roof, stacked west porches, rear appendage; southern portion of merged strip.
2. Openings/features: doors/windows/porches at nomination bay counts and photo rhythm, regular spacing.
3. Materials/refinement: foundation/beltcourse/cornice/brackets/chimneys/quoins as evidenced; palette below. Candidate was stage 3 at judge gate.
5. Judge fix (stage 5, HELD pending re-judge): stacked west porches strengthened (thicker columns with capitals/bases, brackets to house, denser front + side rails both tiers, fasciae), shutters modelled as separate dark panels flanking front/north long windows, cornice brackets denser. House position/split within merged strip still unverified; footprint_problem too-big unchanged.

## Palette / heights

Wall [0.9, 0.88, 0.82, 1], roof [0.3, 0.29, 0.28, 1], accent [0.16, 0.2, 0.22, 1], texture clapboard.
Eave 7.3 m, total 9.6 m (documented dimensions where given, else photo proportion).

## Gaps

- Exact house position within merged strip uncertain - judge/coordinator verification owed; rear appendage extends east beyond strip width, modelled within/just beyond outline; shutters token via dark accent windows.
- Stage-5 fix done per JUDGE.md; independent re-judge still owed, status held until then (footprint problem unchanged, publishable: false).

## Independent Re-Judge — stage 5

Independent judge (did not sculpt/fix), 2026-12-31. Verified `candidate.gltf`
is byte-identical to `rounds/stage-5.gltf`; `render.png` is newer than
stage 5 (not stale), with opposite-view renders checked where the documented
front faces away. Scored against nomination evidence in this README and the
NPS cache (`iowa-2026-12-31/nps-cache`) where present; no Overpass.

| Category | Score |
|---|---|
| Massing/roof | 3.5 |
| Openings/bays | 3.5 |
| Features | 3.5 |
| Materials/color | 3.5 |
| Footprint fit | 2.5 |
| **Mean** | **3.30** |

Verdict: **HELD** (pass = mean >= 3.5, no category < 3, footprint fit
>= 3); status `held`, footprint_problem `too-big`, publishable:
false.

Stacked west porches with columns/rails/brackets verified in opposite view; shutters, long windows, hipped roof and rear appendage legible. Held on fit: house portion only at south end of 42.1m merged strip, split/position unverified.
