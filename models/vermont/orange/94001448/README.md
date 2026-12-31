---
nrhp_ref: '94001448'
name: Ely Boston & Maine Railroad Depot
state: vermont
county: Orange
city: Fairlee
address: US 5 S of jct. with VT 244
gers_id: a6d5f28b-a039-4e80-9d4e-3bb04574d636
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Stacked two-story
  trackside bay sash with spandrel/side lights, broad freight overhang with rafter tails/open soffits,
  10-light transoms on both sides, stock/pass doors and loading-dock platform fix the stage-3 discrepancy
  with no regression to the 24x75 ft partially-two-story massing or clapboard; still held because the
  named footprint is only 62 m2 of the documented 167 m2 depot so the building extends well beyond its
  outline from an anchor 72.5 m from the NRHP point, and bay/freight detail remains plain planes.
lon: -72.178257575
lat: 43.873143175
eave_height_m: 6.2
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94001448.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94001448.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94001448
quality:
  verdict: HELD
  score: 3.1
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Stacked two-story
    trackside bay sash with spandrel/side lights, broad freight overhang with rafter tails/open soffits,
    10-light transoms on both sides, stock/pass doors and loading-dock platform fix the stage-3 discrepancy
    with no regression to the 24x75 ft partially-two-story massing or clapboard; still held because the
    named footprint is only 62 m2 of the documented 167 m2 depot so the building extends well beyond its
    outline from an anchor 72.5 m from the NRHP point, and bay/freight detail remains plain planes.
  sculptor_agent: ae616ac0-f94b-4982-af91-59cf33b9098b
  judge_agent: independent judge (judge-orange-b.json, stage 3)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  - 2.0
footprint_problem: 'partial footprint: named outline 62m2 covers only part of documented 24x75ft (167m2)
  depot; full documented building modelled rooted at named footprint anchor, extending beyond outline
  - held'
sculpt: sculpt.py
anchor:
  lon: -72.178257575
  lat: 43.873143175
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000e958ef81670b52c0ae2ea704c4ef454053f2a08f680b52c0fb3b80eac4ef4540d0c831a3690b52c0de8a694bc2ef45409bcf1495680b52c0fcbdb964c1ef4540e958ef81670b52c0ae2ea704c4ef4540
  bbox:
  - -72.1783226
  - 43.8730894
  - -72.1781926
  - 43.8731969
publishable: false
---

# 94001448 — Ely Boston & Maine Railroad Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement; judged HELD, mean 2.9, see
`JUDGE.md`), `stage-5.gltf` (fix round addressing the judge's largest
discrepancy; no stage-4, judge gate). Stage-5 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 on 2026-12-30 and
rendered with `pipeline/render_gltf_png.py` against the nomination evidence
(regression check in `JUDGE.md`). **Pending independent re-judge; no
stage-5 score claimed. Status held.**

## Evidence

Ely Boston & Maine Depot c.1900, partially two-story wood frame clapboard, 24x75ft parallel to rails, two-story bay window track side projects 3ft x 9.5ft wide, main roof 9/12 ridge parallel tracks, single-story freight house roof 3/12, wide freight overhang open soffits, 2/1 sash (bay 2/2), four freight sliding doors with 10-light transoms, stock doors (Sec.7). Photos 1-3 viewed: 2-story north end, freight south low, trackside bay+awnings.

## Match decision

REASSIGNED to named 'Ely Boston & Maine Railroad Depot' a6d5f28b score 25.0 dist 72.5m; top e9e8ce4e (35.3, 4.7m, 1430m2 diamond) explicitly rejected as oversize rail-yard ML blob; d8909f85 (36.5m, 149m2) rejected - unnamed, shape/axis inconsistent with rail-parallel 24x75ft depot. Anchor = footprint ring vertex-mean (-72.178257575, 43.873143175), never
the NRHP point (-72.17744601599998, 43.87353518900005).
Footprint problem: partial footprint: named outline 62m2 covers only part of documented 24x75ft (167m2) depot; full documented building modelled rooted at named footprint anchor, extending beyond outline - held.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; eave 6.2m,
   total 9.2m. Two-story portion eave 6.2m ridge 9.2m (9/12), freight house eave 3.6m ridge 5.2m (3/12); Overture height 4.8m on partial footprint.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks. Stage-5 fix: Two-story trackside bay rebuilt as stacked lower/upper sash with spandrel panel and side lights instead of one tall window plane; freight roof given the documented broad 30in overhang with exposed rafter tails (open soffits); 10-light freight-door transoms now on both sides; stock/pass doors and trackside loading-dock platform added. Partial-footprint problem remains flagged; documented 24x75ft building unchanged. Candidate bytes 245331, sha256 0ce9552b5e1c61f7247e09e2a5239287272e6f79df2be8295a90622f7105fc5b.
