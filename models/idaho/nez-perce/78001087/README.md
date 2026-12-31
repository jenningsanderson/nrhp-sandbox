---
nrhp_ref: '78001087'
name: St. Stanislaus Catholic Church
state: idaho
county: nez-perce
city: Lewiston
address: 633 5th Ave.
gers_id: 07970f67-80c6-4662-93d6-28db889125ea
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
footprintProblem: none
lon: -117.02385477
lat: 46.41592949
eave_height_m: 7.8
total_height_m: 14.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001087.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001087.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001087
sculpt: sculpt.py
anchor:
  lon: -117.02385477
  lat: 46.41592949
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000001480da0388415dc09600a19a373547407af2fadd85415dc0c07f4e9c37354740a471a8df85415dc0d55350f63b35474098816f3f85415dc0d55350f63b3547408c60884185415dc01aee6d44413547401544937a85415dc05cafe94141354740552a4def87415dc0f06ec04241354740a296e65688415dc05cafe94141354740aeb7cd5488415dc02f2988cb3b3547403dff870588415dc0c4e85ecc3b3547401480da0388415dc09600a19a37354740
  bbox:
  - -117.0239465
  - 46.4157594
  - -117.0237578
  - 46.4160543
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

# 78001087 — St. Stanislaus Catholic Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf`, `stage-6.gltf` (= candidate, stage-6 fix).
Status held: stage-6 fix awaiting independent re-judge; stage-5 judge scores below, no pass claimed.
Match confidence: high (exact name).

## Evidence (Section 7 read; Photos PDF viewed)

Gothic basalt church, 48 ft (14.6 m) octagonal bell tower domical roof with cross, abbreviated cruciform plan gabled transepts, all first-story and belfry openings Gothic arches, abbreviated buttresses at corners and demarcating three side bays, dormers in nave roof, round window front. Photo front from south: tower center, steep nave gable, statue niche right of entry (niche modeled, statue not).

## Match decision

Chosen 07970f67 v1 (score 51.9, name 'Saint Stanislaus', cruciform 14.5x32.6 m) exact-name; rejected d0eb1e1d merged 872 m2 complex east and 7b681162 west block.
Anchor = footprint ring vertex-mean (-117.02385477, 46.41592949), never the NRHP point
(-117.02376141999997, 46.41586893900006).

## Model / stages / palette / heights

1. Massing: footprint-rooted 14.5x32.6 m model on footprint axes (u at 0°,
   see sculpt.py), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos;
   unseen faces kept sparse, no invented grids.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 7.8 m / total 14.6 m from nomination form, documented
dimensions and photo proportion (see sculpt.py SPEC note).
Wall [0.3, 0.26, 0.24, 1], roof [0.32, 0.3, 0.28, 1], accent [0.10, 0.14, 0.18, 1] (dark glazing), texture stone.
Gaps: Transept extent within footprint width; dormers from text only. Mapillary not used — NPS text/photos were sufficient.

## Stage 5 fix (2026-12-30)

Plain dark-glazing sash/picture/arch/disc openings via local helpers (no X/star muntins; outward from model centre, not merged centroid), wall baseColorFactor so documented wall colour reads without texture, floating elements seated, merged/complex/unsure models kept inset at documented scale; FOOTPRINTS/anchor unchanged. Tower-nave gap closed: nave walls/roof extended into front block so octagonal tower (s.cyl, seated) joins cruciform nave/transept; side Gothic windows moved onto actual nave walls in three bays with buttresses, statue niche added right of entry, domical cone + cross top at 14.6m total, dormers seated. Stage-5 = candidate, verified no-arg run; `rounds/stage-5.gltf` is the candidate copy. Awaiting independent re-judge; no pass claimed.

## Stage 6 fix (2026-12-30)

Stage-5 independent re-judge (JUDGE.md): 3/4/3/3/4 = 3.40, HELD, footprintProblem: none. Largest discrepancy: octagonal tower squat with flattened domical cap vs tall 48 ft photo tower.

Tower narrowed (r 2.35 m) and shaft raised to 12.9 m with trim string/cornice rings, taller domical cone to 14.15 m and cross topping at the documented 14.6 m (48 ft); front gable lowered to 9.5 m and nave ridge to 10.9 m so the belfry (Gothic openings front and both sides) rises clear.

Plain dark-glazing sash/arch/disc openings retained (no X/star muntins), FOOTPRINTS/anchor unchanged, sculpt.py clean standalone with no stage parameter. Stage-6 = candidate, verified no-arg run (`uv run python sculpt.py`, PATH=$HOME/.local/bin:$PATH); `rounds/stage-6.gltf` is the candidate copy. Awaiting independent re-judge; no pass claimed.

## Judge reviews

# Independent judge — 78001087

Independent critical judge (did not sculpt this model). Rendered stage-3 in
4 rotations (az0/90/180/270) and compared against nomination Section 7 text
and Photos sheet in cache-tranche2-5, plus the match record in README.md.
Renderer painter ordering/default wall colour obscure some openings, so
materials scored from sculpt.py WALL/ROOF/ACCENT/TEXTURE and openings from
geometry calls. Pass bar: mean>=3.5, no category<3, footprint>=3; merged/
complex/assumptive footprints are capped below 3.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit.

Scores: 2/4/4/3/3 = 3.20
Verdict: HELD
Largest discrepancy: Massing gap: tower block ends at V0+6.5 and nave walls start at V0+13.5, leaving a ~7m open gap so the octagonal tower reads detached from the cruciform nave/transept in all rotations.
footprintProblem: none

Exact-name cruciform footprint, Gothic side/front openings, round window, buttress boxes, dormers, domical octagonal tower and cross are documented; statue niche is missing and cross overshoots the 14.6m tower height.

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
Largest discrepancy: Octagonal tower is now joined to the nave but reads squat with a flattened domical cap, barely rising above the front gable, against the tall narrow 48ft tower in the photo.
footprintProblem: none

Regression check vs stage-3 (3.20): improved, no regression. Tower-nave gap closed, Gothic side/front openings in three buttressed bays, round window, statue niche, dormers and cross topping at 14.6m are present.

## Final independent re-judge — stage-6

Independent critical judge (did not sculpt this model). Rendered
rounds/stage-6.gltf in 4 rotations (az0/90/180/270) and compared against
nomination Section 7 text and Photos sheet in cache-tranche2-5, plus README;
regression-checked against stage-5. Painter ordering clips some openings, so
openings/materials cross-checked against geometry/palette; plain dark sash/
arch/disc only, no X/star muntins found. Pass bar: mean>=3.5, no category<3,
footprint>=3; too-big/unsure-match footprints capped below 3. Category order:
massing/roof, openings/bays, features, materials/color, footprint fit.
Regression: flat vs stage-5 3.40; narrower/taller shaft is largely hidden by nave/gable, Gothic/round openings retained, no regression.

Final scores: 3/4/3/3/4 = 3.40
Verdict: HELD
Largest discrepancy: Tower tops at documented 14.6m/48ft but visible octagonal belfry still reads as a short drum barely clearing the front gable, unlike the tall narrow photo tower; basalt wall and roof are near-identical dark tones.
footprintProblem: none
