---
nrhp_ref: '72001576'
name: Tillinghast, Charles, House
state: rhode-island
county: Newport
city: Newport
address: 243-245 Thames St.
gers_id: 5a5f0dd8-e889-4af9-816f-66edb10f186e
overture_version: 1
status: finished
lon: -71.3147819
lat: 41.4868167
eave_height_m: 7.2
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/72001576.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/72001576.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/72001576
sculpt: sculpt.py
anchor:
  lon: -71.3147819
  lat: 41.4868167
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000009ccd9923d451c02fc5b01e52be44402294522b27d451c0592ab9d452be444099993ee026d451c0799dc36b4dbe444047d565e723d451c014beadaa4dbe4440009ccd9923d451c02fc5b01e52be4440
  bbox:
  - -71.3148907
  - 41.4867377
  - -71.3146729
  - 41.4869028
publishable: true
held_reason: null
footprint_problem: too-big
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: a753997f-7b9e-46a4-9582-151a08daebc6
  judge_agent: 2321ecea-901f-442d-87a0-90d776601296
  fix_agent: 01c58109-402c-4ab3-a186-e4e48cc5e03a
  rejudge_agent: d275482a-fa95-444a-ba6a-5ea784f80711
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 72001576 — Tillinghast, Charles, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified standalone (see report). Rendered with
`pipeline/render_gltf_png.py` and compared with the nomination photos.
**Stage-5 fix after independent judge (stage-3 3/2.5/2.5/2.5/3 = 2.70 HELD, too-big); awaiting re-judge, no new score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

- Much altered two-and-one-half-story gable-roof house c.1710-1720, long facade on Thames St, clapboarded walls/timber framing on brick foundation, front roof overhang and plastered coved cornice now sheathed in wood; first story modern wood/plate-glass neo-Colonial storefront; second story single and paired 6/6 sash; two-story flat-roofed rear ell with loft opening; abuts Thames sidewalk on corner lot in solid street facade.

## Match decision

Chosen 5a5f0dd8 v1 score36.2/3.8m area273m2, nearest with margin over 28.4; footprint is squarish merged house+rear ell, documented main house inset on Thames (west) side and ell modelled east within footprint. Flagged too-big.
Chosen GERS 5a5f0dd8-e889-4af9-816f-66edb10f186e (Overture version 1).
Anchor = footprint ring vertex-mean (-71.31478195, 41.48681670), never the NRHP point.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: explicit documented palette/texture in `sculpt.py`,
   panelized walls/roofs, openings proud; eave 7.2m / total 10.4m
   from documented storeys/form.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering is a plain band, not modelled text. Held,
publishable false, awaiting independent re-judge after stage-5 fix.

## Stage-5 fix (judge stage-3: 3/2.5/2.5/2.5/3 = 2.70 HELD, too-big)

Thames facade rebuilt photo-true, not symmetrised/doubled: two plate-glass storefront windows, off-centre door, sign band, brick piers, two pairs of shuttered sash (outer shutters), white clapboard. Roof steepened (ridge 11.2m), tall brick (roof-mat) chimney at south gable end, attic pair + gable-end shuttered windows, ell loft opening/hoist beam, brick foundation/piers differentiated. Clapboard texture.
Panelized walls/roofs, openings proud, valid texture in `sculpt.py`;
standalone `sculpt.py` (no arguments) writes `candidate.gltf` =
`rounds/stage-5.gltf`, sha256 `3ec9ede32fde5f915e98ed6b685adb2fd0b4a6c309eb492673052ba70bcd25f8` (exact hash verified).
Facade-facing z-buffer renders (cache-newport-6/judge/72001576-stage5-sheet.png)
were rendered from that exact candidate hash and compared with
Section 7/photos. Held, publishable false, awaiting independent re-judge.

## Stage-7 fix (independent re-judge of stage-5: 3.5/3.5/3.5/3.5/3 = 3.40 FAIL)

Ell loft opening made real: full-height ledged wooden loft door (1.56 m wide, 3.98-6.16 m, brown roof-mat door in dark frame with trim ledges/stile) on the east ell face, replacing the centre upper window it previously overlapped as a slit; projecting hoist beam above the parapet with brace steps and pulley block. North ell wall fenestrated (two bays x two floors). Thames St facade kept photo-true (two plate-glass storefronts, off-centre door, paired shuttered sash, white clapboard); sign band deepened with accent rails. Roof/chimney polish: ridge cap, eave gutters, ell parapet, corbelled chimney cap/flashing, stack lowered to 11.98 m. Too-big merged footprint stands; GERS unchanged.
Panelized walls/roofs, openings proud, valid texture/colours in `sculpt.py`;
standalone `sculpt.py` (no arguments) writes `candidate.gltf` =
`rounds/stage-7.gltf`, sha256 `c1395f96540d7719a7cecd8afcce3566d5129f402e539eab717352b727592ab1` (exact hash verified, 0 degenerate tris).
Facade-facing z-buffer renders (cache-newport-6/stage7-renders/72001576-sheet.png:
S/N/E/W facades, isometrics, top) were rendered from that exact candidate
hash and compared with Section 7/photos and the judge sheets. Held,
publishable false, awaiting independent re-judge; no new score claimed.

## Judge reviews

# Judge review — 72001576 Tillinghast, Charles, House

Independent critical judge (Newport tranche N6; did not sculpt these).
Scored against nomination Section 7 + Photos in cache-newport-6 and own
facade-facing z-buffer renders (cache-newport-6/judge/72001576-sheet.png (own z-buffer renders: from +z/-z/+x/-x facade-facing, two isometrics, top; +z=south, -z=north, +x=east, -x=west)), not the
sculptor's isometric rear-biased render. Candidate hash verified equal to
rounds/stage-3.gltf (sha256 match) before scoring; geometry unchanged.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit.

Final scores: 3/2.5/2.5/2.5/3 = 2.70
Verdict: HELD
Largest discrepancy: Thames St facade is symmetrised and doubled — four storefront bays plus central door and six upper windows, tan walls — where the photo shows two plate-glass storefront windows, paired shuttered sash above and white clapboard
footprintProblem: too-big

## Identity / match assessment

Match accepted: nearest footprint with margin (36.2, 3.8 m), 277 m2
squarish merged house+ell. The documented main house is inset on the
Thames (west) side with the ell east inside the footprint — the right
treatment of a too-big footprint, and the inset reads in top view.

## Per-category justification

- Massing/roof 3/5: 2.5-storey gable house with eave to Thames St and
  lower flat/shed-roofed rear ell; roof pitch shallower than the steep
  gable in the corner photo, chimney small/black mid-ridge vs tall
  brick stack at the gable end.
- Openings/bays 2.5/5: storefront doubled/symmetrised (see largest
  discrepancy); upper floor six windows vs two shuttered pairs;
  gable-end fenestration (attic pair, second-floor windows) not
  reproduced; ell windows generic, no loft opening.
- Features 2.5/5: coved cornice band and storefront pilasters present;
  shutters, sign band and end chimney absent.
- Materials/color 2.5/5: tan walls vs white clapboard in photo; brick
  foundation/storefront piers not differentiated.
- Footprint fit 3/5: inset-within-too-big-footprint approach is
  correct and honestly flagged; main house does not fill the merged
  footprint, by design.

## Fix list (next round, largest first)

1. Rebuild Thames facade from the photo: two storefront windows,
   off-centre door, two pairs of shuttered 6/6 sash above, white
   clapboard, sign band.
2. Steepen roof, move chimney to tall brick stack at gable end, add
   attic pair and gable-end windows.
3. Add ell loft opening; differentiate brick foundation/piers.

## Independent re-judge — stage-5 (stage-3 rematch Portsmouth)

Independent re-judge (Newport N6, depth-2), did not sculpt or fix. Candidate = stage-5 verified in README and by hash (sha256 3ec9ede32fde...).
Re-judge scores: massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint 3.0, mean 3.40
Verdict: FAIL (pass bar mean>=3.5, none<3, footprint>=3)
Largest discrepancy: Thames facade is now photo-true, but the ell loft opening is only a tiny slit in the east elevation (hoist beam does not read) and the merged too-big footprint still makes the house+ell block squarer/heavier than the documented street house; sign band is faint.
footprintProblem: too-big

- Candidate verified byte-identical to rounds/stage-5.gltf, sha256 3ec9ede32fde... = README hash, different from stage-3; bbox 17.7x17.4 m, height 12.4 m (chimney above README total 11.2 m), 0 degenerate tris.
- Own facade-facing z-buffer sheet cache-newport-6/rejudge-renders/72001576-sheet.png vs README Section 7/photo evidence.
- Thames (west) facade verified rebuilt, not symmetrised/doubled: two plate-glass storefront windows, off-centre door, brown brick piers/foundation, two pairs of shuttered sash above, white clapboard. Roof steepened, tall brown brick chimney at south gable end, attic pair and gable-end windows present; flat-roofed rear ell east within footprint.
- Ell fenestration regular but loft opening/hoist beam weak; north ell wall sparse. Too-big merged footprint with main house inset on Thames side is the right treatment, footprint fit 3.0.

## Independent re-judge — stage-7

Independent re-judge (Newport N6, depth-2), did not sculpt or fix. Candidate = stage-7 verified in README and by hash (sha256 c1395f96540d...).
Re-judge scores: massing 3.5, openings 4.0, features 3.5, materials 3.5, footprint 3.0, mean 3.50
Verdict: PASS (pass bar mean>=3.5, none<3, footprint>=3)
Largest discrepancy: The merged too-big footprint still makes the house+ell block squarer/heavier than the documented Thames St house, and the hoist beam above the loft door barely reads (small block at the parapet in facade view, clearer only in isometric/top); sign band remains a thin dark line.
footprintProblem: too-big

- Candidate verified byte-identical to rounds/stage-7.gltf, sha256 c1395f96540d7719a7cecd8afcce3566d5129f402e539eab717352b727592ab1 = README hash; bbox 18.1x17.4 m, height 12.0 m, 2362 tris, 0 degenerate tris.
- Own facade-facing z-buffer sheet cache-newport-6/rejudge7-renders/72001576-sheet.png (S/N/E/W + isos + top, plus loft crop) vs README Section 7/photo evidence; no sculptor render relied on.
- Stage-7 fixes verified: east ell face now has a full-height ledged wooden loft door in a dark frame replacing the former slit/window overlap, with hoist block above the parapet; north ell wall fenestrated two bays x two floors; ell parapet, ridge cap, gutters and corbelled chimney cap present.
- Thames St (west) facade kept photo-true, not symmetrised/doubled: two plate-glass storefronts, off-centre door, brown brick piers/foundation, two pairs of shuttered sash above, white clapboard; steep roof and tall brick chimney at the south gable end. Too-big merged footprint with main house inset on the Thames side remains the right treatment, footprint fit 3.0 despite the pass.
