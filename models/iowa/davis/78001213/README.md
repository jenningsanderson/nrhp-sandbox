---
nrhp_ref: '78001213'
name: Findley, William, House
state: iowa
county: Davis
city: Bloomfield
address: 302 E. Franklin St.
gers_id: f525558a-43cb-4f5f-95d4-8d028ba36513
status: held
held_reason: "Round-arched keystoned windows, enlarged arched porch (opposite view), denticular cornice/brackets, cement chimneys and light frame 1917 addition legible; pale glazing weakens materials. Held on fit: T-plan modelled within regularised merged outline, split estimated."
footprint_problem: wrong-shape
lon: -92.41212733
lat: 40.75041017
eave_height_m: 7.1
total_height_m: 9.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001213.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001213.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001213
quality:
  verdict: HELD
  mean: 3.20
  scores: {massing_roof: 3.5, openings_bays: 3.5, features: 3.5, materials_color: 3.0, footprint_fit: 2.5}
  footprint_problem: wrong-shape
  held_reason: "Round-arched keystoned windows, enlarged arched porch (opposite view), denticular cornice/brackets, cement chimneys and light frame 1917 addition legible; pale glazing weakens materials. Held on fit: T-plan modelled within regularised merged outline, split estimated."
  review_status: "independent re-judge stage 5 (did not sculpt/fix), 2026-12-31; see Independent Re-Judge section"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -92.41212733
  lat: 40.75041017
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 4
  footprint_wkb_hex: 010300000001000000070000007cef6fd05e1a57c0adc266800b6044404c6bd3d85e1a57c0b0e3bf4010604440ecfa05bb611a57c0e0675c38106044401b7fa2b2611a57c088b839950c604440d5ec8156601a57c059349d9d0c604440d5ec8156601a57c0dc4603780b6044407cef6fd05e1a57c0adc266800b604440
publishable: false
---

# 78001213 - Findley, William, House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; clean final script, no stage parameter). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with nomination
photos/drawings where digitized. No generic generator, no photo textures.
Index/county README are the coordinator's; not touched here. Status: **held, stage-5 fix done, pending re-judge** (stage-3 judge scores in
front matter/JUDGE.md; no re-judge scores claimed).

## Evidence (nomination Section 7 read; photos/drawings viewed)

T-plan brick house, common bond, stone foundation; main block 2 bays deep x 3 wide, rear wing 3 bays long; brick chimney (cement-covered) toward each gable end; round-arched 2/2 sash with keystoned hoods, basement segmental arches; central round-arched entrance sheltered by small wooden porch repeating arch, narrow denticular cornice, small pendant brackets; main gable roof wide denticular cornice, paired brackets, partial returns; rear wing plain cornice; gone: tall shutters, porch-roof balustrade, two-storey north porch of rear wing - none modelled; 1917 one-storey frame structure attached to south end of main block. Photos from northwest/north: 2-storey brick, arched sash pairs, central arched porch, bracketed eaves, gable facing front-right, frame addition side.

## Match decision / footprintProblem

Index GERS f525558a point-in-footprint, 212.4 m2; outline main rectangle 15.0x12.4 m + SE projection vs T-plan description: wrong-shape (merged/regularised ML outline). Modelled main block + rear wing + south frame addition within outline; anchor ring vertex-mean, unverified.

footprint_problem: **wrong-shape**

## Stages

1. Massing: T-plan brick main+rear wing in outline, arched sash, central arched porch, south frame addition.
2. Openings/features: doors/windows/porches at nomination bay counts and photo rhythm, regular spacing.
3. Materials/refinement: foundation/beltcourse/cornice/brackets/chimneys/quoins as evidenced; palette below. Candidate was stage 3 at judge gate.
5. Judge fix (stage 5, HELD pending re-judge): 1917 addition rebuilt as light frame (trim walls, dark glazing, clapboard shadow lines) instead of brick-red, central round-arched porch front/columns/dentils enlarged, main denticular cornice deepened with denser brackets on three sides, cement-covered chimneys enlarged toward each gable end. Rear-wing/frame split still estimated; footprint_problem wrong-shape unchanged.

## Palette / heights

Wall [0.55, 0.32, 0.24, 1], roof [0.34, 0.33, 0.32, 1], accent [0.88, 0.86, 0.8, 1], texture brick.
Eave 7.1 m, total 9.9 m (documented dimensions where given, else photo proportion).

## Gaps

- Front orientation taken as north from photo captions; rear wing vs 1917 frame split estimated; log cabin/schoolhouse on lot are non-qualifying museum structures, not modelled.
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
| Materials/color | 3.0 |
| Footprint fit | 2.5 |
| **Mean** | **3.20** |

Verdict: **HELD** (pass = mean >= 3.5, no category < 3, footprint fit
>= 3); status `held`, footprint_problem `wrong-shape`, publishable:
false.

Round-arched keystoned windows, enlarged arched porch (opposite view), denticular cornice/brackets, cement chimneys and light frame 1917 addition legible; pale glazing weakens materials. Held on fit: T-plan modelled within regularised merged outline, split estimated.
