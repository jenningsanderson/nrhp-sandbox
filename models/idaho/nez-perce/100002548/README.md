---
nrhp_ref: '100002548'
name: Carnegie Library
state: idaho
county: nez-perce
city: Lewiston
address: 101 5th St.
gers_id: 7cf9bcb4-58a7-41d0-8b28-17cdb1b0237f
overture_version: 5
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
footprintProblem: none
lon: -117.02660065
lat: 46.42017883125
eave_height_m: 5.4
total_height_m: 7.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100002548.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100002548.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100002548
sculpt: sculpt.py
anchor:
  lon: -117.02660065
  lat: 46.42017883125
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000011000000da18e027b3415dc08696d0b8cb354740f126648cb4415dc0ebd10ac2cb3547407ac5538fb4415dc06f4095e4ca354740a943b813b6415dc0d47bcfedca354740e4ff441bb6415dc0b726dd96c8354740d96b30c3b5415dc0f9e75894c8354740df8728cbb5415dc0b8ea950dc635474086144db1b4415dc012eedf06c6354740d912a8b4b4415dc0bf7ff3e2c4354740b65906e6b2415dc030c50bd8c43547402dbb16e3b2415dc0dcda1dadc5354740c3386ee7b1415dc0cb9d3ea7c5354740c93d5dddb1415dc022c32adec8354740f965d58cb1415dc0f8437ddcc8354740e728f686b1415dc0e65c8aabca35474063b7cf2ab3415dc0e0579bb5ca354740da18e027b3415dc08696d0b8cb354740
  bbox:
  - -117.0267399
  - 46.4200697
  - -117.0264604
  - 46.4202807
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100002548 — Carnegie Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf`, `stage-6.gltf` (= candidate, stage-6 fix).
Status held: stage-6 fix awaiting independent re-judge; stage-5 judge scores below, no pass claimed.
Match confidence: high (point-in-footprint).

## Evidence (Section 7 read; Photos PDF viewed)

Renaissance Revival Carnegie library, brick on basalt/concrete basement. North facade symmetrical, pedimented full-height central entrance bay projecting, Palladian entry round arch + fanlight flanked rectangular windows, Corinthian columns, entablature/fretwork/coiled brackets, three 1/1 windows each side with concrete hoods/keystones, basement windows below; east/west historic portion three windows, rear addition stepped back plainer brick/concrete, south addition T-shaped split-level with cantilevered pediment entry, chimney SW. Photos north facade, south/east/west elevations, aerial showing historic north + addition south. Photos PDF is a stub; photos are in Text PDF.

## Match decision

Chosen 7cf9bcb4 v5 (score 90, point-in-footprint, 21.4x23.3 m). Historic north block modeled at full height; south addition demoted lower/plainer (merged historic+addition footprint flagged, historic portion not overscaled southward).
Anchor = footprint ring vertex-mean (-117.02660065, 46.42017883125), never the NRHP point
(-117.02657599999998, 46.420169000000044).

## Model / stages / palette / heights

1. Massing: footprint-rooted 21.4x10.0 m model on footprint axes (u at 0°,
   see sculpt.py), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos;
   unseen faces kept sparse, no invented grids.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 5.4 m / total 7.9 m from nomination form, documented
dimensions and photo proportion (see sculpt.py SPEC note).
Wall [0.70, 0.55, 0.40, 1], roof [0.35, 0.3, 0.26, 1], accent [0.10, 0.14, 0.18, 1] (dark glazing), texture brick.
Gaps: Addition modeled as demoted mass only; pediment fretwork not modeled. Mapillary not used — NPS text/photos were sufficient.

## Stage 5 fix (2026-12-30)

Plain dark-glazing sash/picture/arch/disc openings via local helpers (no X/star muntins; outward from model centre, not merged centroid), wall baseColorFactor so documented wall colour reads without texture, floating elements seated, merged/complex/unsure models kept inset at documented scale; FOOTPRINTS/anchor unchanged. Buff-brick tone corrected; historic hip lowered/flattened and central pedimented bay enlarged (8m wide, 3m projection, pediment to total) with Palladian entry and flanking sash on its face; south addition rebuilt T-shaped split-level in plainer trim tone with cantilevered pediment entry slab on brackets over south door, addition sash, entablature brackets, chimney seated. Stage-5 = candidate, verified no-arg run; `rounds/stage-5.gltf` is the candidate copy. Awaiting independent re-judge; no pass claimed.

## Stage 6 fix (2026-12-30)

Stage-5 independent re-judge (JUDGE.md): 3/4/3/3/4 = 3.40, HELD, footprintProblem: none. Largest discrepancy: heavy hip slab, shallow central pediment, blank south-addition side walls.

Hip lowered/lightened (ridge 6.25 m, overhang 0.30 m, longer inset) so it sits behind the bay; central bay walls lowered to 6.0 m with pediment steepened to 7.9 m total, tympanum disc and entablature brackets added; south T addition rebuilt in brick (not pale trim) with plain sash on both side walls of both tiers. Fretwork/coiled brackets remain simplified.

Plain dark-glazing sash/arch/disc openings retained (no X/star muntins), FOOTPRINTS/anchor unchanged, sculpt.py clean standalone with no stage parameter. Stage-6 = candidate, verified no-arg run (`uv run python sculpt.py`, PATH=$HOME/.local/bin:$PATH); `rounds/stage-6.gltf` is the candidate copy. Awaiting independent re-judge; no pass claimed.

## Judge reviews

# Independent judge — 100002548

Independent critical judge (did not sculpt this model). Rendered stage-3 in
4 rotations (az0/90/180/270) and compared against nomination Section 7 text
and Photos sheet in cache-tranche2-5, plus the match record in README.md.
Renderer painter ordering/default wall colour obscure some openings, so
materials scored from sculpt.py WALL/ROOF/ACCENT/TEXTURE and openings from
geometry calls. Pass bar: mean>=3.5, no category<3, footprint>=3; merged/
complex/assumptive footprints are capped below 3.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit.

Scores: 3/4/3/3/4 = 3.40
Verdict: HELD
Largest discrepancy: Historic block's hipped roof is too prominent and central pedimented bay too small; south T-shaped split-level addition is a blank flat block without its cantilevered pediment entry.
footprintProblem: none

Point-in footprint, north symmetry with three windows each side plus basement windows, arched Palladian entry, columns/steps and three-window sides match; fretwork/coiled brackets and buff brick tone are simplified.

## Final independent re-judge — stage-5

Independent critical judge (did not sculpt this model). Rendered
rounds/stage-5.gltf in 4 rotations (az0/90/180/270) and compared against
nomination Section 7 text and Photos sheet in cache-tranche2-5, plus the
match record in README.md; regression-checked against the stage-3 scores
above. Painter ordering in the renderer clips some openings, so openings
were cross-checked against geometry calls and materials against sculpt.py
palette/material assignments. Pass bar: mean>=3.5, no category<3,
footprint>=3; merged/complex/unsure/identity footprints are capped below 3.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit.

Final scores: 3/4/3/3/4 = 3.40
Verdict: HELD
Largest discrepancy: Historic hipped roof still reads as a heavy slab and the enlarged central pedimented bay's pediment is shallow; south T-shaped split-level addition is plainer but its side walls are blank and fretwork/coiled brackets are simplified.
footprintProblem: none

Regression check vs stage-3 (3.40): flat. North symmetry (three windows each side plus basement windows, one pair partly hidden by the projecting bay), Palladian entry, columns/steps, three-window sides and cantilevered south pediment entry are present; buff-brick tone improved.

## Final independent re-judge — stage-6

Independent critical judge (did not sculpt this model). Rendered
rounds/stage-6.gltf in 4 rotations (az0/90/180/270) and compared against
nomination Section 7 text and Photos sheet in cache-tranche2-5, plus README;
regression-checked against stage-5. Painter ordering clips some openings, so
openings/materials cross-checked against geometry/palette; plain dark sash/
arch/disc only, no X/star muntins found. Pass bar: mean>=3.5, no category<3,
footprint>=3; too-big/unsure-match footprints capped below 3. Category order:
massing/roof, openings/bays, features, materials/color, footprint fit.
Regression: flat vs stage-5 3.40; south-addition blank/pale regression fixed, no X/star sash, openings seated.

Final scores: 3/4/3/3/4 = 3.40
Verdict: HELD
Largest discrepancy: Hip still reads as a dominant dark slab over a shallow central pediment and tan walls understate the documented red brick; south addition now brick with side sash, fretwork/coiled brackets simplified.
footprintProblem: none
