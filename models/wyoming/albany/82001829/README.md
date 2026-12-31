---
nrhp_ref: '82001829'
name: Lehman-Tunnell Mansion
state: wyoming
county: Albany
city: Laramie
address: 618 Grand Ave.
gers_id: 2726cc87-f93a-452a-a525-d2019e1dcaad
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: wrong-shape
footprint_evidence: named 'Lehman-Tunnell House' footprint 2726cc87-f93a-452a-a525-d2019e1dcaad
  v2 (OpenStreetMap + Microsoft ML Buildings, height 5.78 m, 133.9 m2, 1.8 m from
  NRHP point) is a plain skewed rectangle with 10.8x15.2 m envelope against the documented
  43x27 ft (13.1x8.2 m) plan plus 8.5x12 ft front half-porch and bowed 7th Street
  bay; unnamed footprint 7a76b6d8 west is the neighbouring house
lon: -105.5886994
lat: 41.310450275
eave_height_m: 7.2
total_height_m: 11.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001829.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001829.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001829
sculpt: sculpt.py
anchor:
  lon: -105.5886994
  lat: 41.310450275
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  source: overture 2026-12-16.0 (wyoming-matches.json)
  version: 2
  wkb: 0103000000010000000500000066d24b31ac655ac0f24982cbbea74440b30a9b01ae655ac045a40117bfa74440fa43334fae655ac0067f64dfbaa74440ae0be47eac655ac047e4bb94baa7444066d24b31ac655ac0f24982cbbea74440
  bbox:
  - -105.588764
  - 41.3103815
  - -105.5886348
  - 41.3105191
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
publishable: false
---

# 82001829 - Lehman-Tunnell Mansion

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself plus `rounds/stage-1..3.gltf` and `rounds/stage-5.gltf`; `candidate.gltf` equals stage 5, cmp-verified, sha256 3f28220797c1d42dc2bea899d1bd9126616c18db27de4b8b6326d387b2249b18). Rendered with `pipeline/manual/render_fit.py` (`render.png`, SE view) and visually compared with the nomination front and 7th Street photos. No generic generator, no photo textures, no Mapillary. Index/county README/JUDGE are the coordinator's; not touched. Status: **PENDING RE-JUDGE** (stage 5 below), publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Text+Photos fetched to shared Wyoming NPS cache 2026-12-30; Section 7 and addendum read, photos viewed (front facing Grand Ave. with round-head window, arched upper porch, geometric gable detail; 7th Street side with bowed bay, half-cone roof, braceleted chimney; rear shingle gable with open railed stoop; interior stair with stained glass). 1891 Queen Anne at 7th St./Grand Ave., 2.5 stories, 43x27 ft rectangular plan, gable roof, rock-faced stone foundation, brick with fish-scale shingle in gable ends and upper porch, two-story front half-porch 8.5x12 ft with balcony above, two-story bowed wall on the 7th Street side ending in a half-cone roof, west dormer with half-cone and art-glass window, regular double-hung windows with stone sills/lintels, three tall thin chimneys with iron brace rods (two west ones cut down to near roof level).

## Match decision / footprintProblem evidence

Named "Lehman-Tunnell House" footprint `2726cc87-f93a-452a-a525-d2019e1dcaad` v2 (OpenStreetMap + Microsoft ML Buildings, height 5.78 m, 1.8 m from the NRHP point) is the house at 618 Grand Ave.; the unnamed footprint immediately west is the neighbouring house. Its plain skewed rectangle (10.8x15.2 m envelope) fills the porch and bay notches and exceeds the documented 13.1x8.2 m plan, hence footprintProblem: `wrong-shape` (single value). The model builds the documented plan, porch and bowed bay inside the envelope. Anchor is the footprint ring vertex-mean (closing vertex excluded), never the NRHP point.

## Stages

1 Massing: 2.5-story brick block, steep gable ridge N-S, two-story arched front porch on east half of front, bowed east bay with half-cone roof. 2 Openings/features: round-head front window, paired upper windows, porch arches both levels with balcony rail and steps, bay and side windows, west half-cone dormer, rear gable windows and stoop with shed roof, three chimneys. 3 Materials: stone foundation band, string courses, fish-scale gable bands with geometric squares, chimney bracelets, stone sills.

## Palette / heights

Dark red brick, dark shingle roof, light stone trim. Heights photo-estimated: eave 7.2 m, ridge 10.6 m, west chimney 11.4 m (Overture height 5.78 m reads low for 2.5 stories plus steep gable).

## Gaps / unmodelled

Exact porch arch profiles, fish-scale shingle pattern (differentiated by tone at stage 5, not patterned), art/stained glass and interior woodwork out of scope; west elevation window rhythm regularised from the text ("fenestration is regular"). No Mapillary needed; NPS photos were sufficient.

## Stage 5 fix round (2026-12-30, pending re-judge)

Judge HELD 2.90 fixes, hand-edited in `sculpt.py` behind `stage>=5`
(stages 1-3 regenerated byte-identical; `candidate.gltf` ==
`rounds/stage-5.gltf`, cmp-verified, sha256 above; FOOTPRINTS and
footprint-ring vertex-mean anchor unchanged): (1) front porch rebuilt
open both levels — brick piers/posts, voussoir arch bands with trim
outline, fish-scale spandrel, balcony rail front+east, lower geometric
balustrade, door/window on the house wall behind; solid black arch
infill removed (`render-front.png`, photo 1); (2) bowed bay slimmed
from a 1.65 m-radius cylinder to a shallow bow 0.95 m proud with three
narrow windows per floor and a steeper half-cone (6.5 -> 8.95 m)
(`render-east.png`, photo 2); (3) chimney bracelet rings replaced by
five thin dark coursing bands + vertical iron brace rods on the 7th
Street stack (nomination: five-bracelet coursing, iron brace rods);
tall west stack and cut-down rear stack kept as judged; (4) fish-scale
shingle differentiated: dark front gable triangle behind the geometric
squares, dark porch-gable triangle + squares, light rear shingle gable
(`render-rear.png`, photo 3); (5) projections pulled toward the
10.8x15.2 m envelope: porch front -7.7 -> -7.35 m with two shallow
steps, rear stoop depth 1.25 -> 0.85 m, bay east extent 5.45 -> 4.76 m;
model span now 10.3 x 15.8 m (was 11.0 x 17.2 m) — steps/stoop still
project past the skewed outline as they do in reality, reconciled here
rather than hidden. Status: **PENDING RE-JUDGE**, publishable false.
JUDGE.md untouched.

## Judge reviews

# Judge review — 82001829 Lehman-Tunnell Mansion (stage 3)

Independent judge (did not sculpt this model), 2026-12-30. Very critical
pass against nomination Section 7/addendum and photos (NPS cache sheet
viewed: Grand Ave. front, 7th Street side, rear, interior stair),
README, sculpt.py and render.png (SE view). Pass bar: mean >= 3.5, no
category < 3, footprint fit >= 3. Ship-everything rule: HELD means below
the bar and needing another fix round, not withheld. Judge touched only
this JUDGE.md; sculpt.py/README not edited.

## Scores (0-5)

| Massing | Openings | Features | Materials | Footprint | Mean | Verdict |
|---|---|---|---|---|---|---|
| 3.0 | 3.0 | 2.5 | 3.0 | 3.0 | **2.90** | **HELD** |

## Evidence / identity / footprintProblem

Evidence: 1891 Queen Anne, 2.5 stories, documented 43x27 ft
(13.1x8.2 m) plan, steep gable, rock-faced stone foundation, brick with
fish-scale shingle gable ends/upper porch, two-story front half-porch
8.5x12 ft with balcony, round-head front window, geometric gable detail,
two-story bowed 7th Street bay with half-cone roof, west half-cone
dormer, regular double-hung windows with stone sills/lintels, three tall
thin chimneys with iron brace rods.

Identity: FIRM. Named "Lehman-Tunnell House" footprint 2726cc87 at
618 Grand Ave., 1.8 m from the NRHP point; the unnamed footprint west is
the neighbour. footprintProblem = `wrong-shape`: the plain skewed
rectangle (10.8x15.2 m envelope) fills the porch/bay notches and exceeds
the documented plan. The model correctly builds the documented
8.2x13.2 m block with porch and bowed bay, but the finished model spans
11.0x17.2 m — porch/steps south, rear stoop north, bay and chimneys
east/west all overshoot the footprint envelope — so footprint fit is
only 3.0. Anchor is the footprint ring vertex-mean (verified false).

Candidate verification: candidate.gltf == rounds/stage-3.gltf,
byte-identical (cmp clean), sha256
469796ad52cab57c196153f163e2d7bd4d9ff8b4f38a81de7a528e06621d3984.
Height 11.4 m (Overture 5.78 m rightly rejected as too low).

## Largest remaining discrepancy

The defining two-story front porch reads as solid black arched infill
panels, not as the open arched porch with balcony rail in photo 1; the
porch gable roof also sits awkwardly against the main front gable. The
bowed bay is a near-full cylinder with a flattened half-cone, heavier
than the photographed bowed wall, and the chimney "bracelets" render as
exaggerated light rings rather than iron brace rods.

## Regression / detail check

Stage 3 adds foundation/string-course bands, gable squares, shingle
bands and chimney bracelets; gable geometric detail is present but the
fish-scale shingle itself does not read, and the rear shingle gable
(photo 3, light) is not differentiated. Windows are regular; the
round-head front window and paired upper windows are present. West
fenestration is regularised from text, as labelled. No stage regression,
but stage-3 detail does not cure the solid-porch stage-1 decision.

## Specific fixes for next round

1. Rebuild the front porch as open arches both levels with visible
   balcony rail and porch trim; remove the solid black arch infill.
2. Slim the bowed bay to a shallow bowed wall and steepen its half-cone
   roof toward photo 2; check bay window count/rhythm.
3. Replace chimney bracelet rings with thin dark brace rods; keep the
   tall west and 7th-Street stacks, cut-down rear stack as modelled.
4. Differentiate fish-scale shingle gable ends/upper porch and the light
   rear shingle gable from the brick field.
5. Pull porch steps/rear stoop/bay projections back inside or explicitly
   reconcile them with the 10.8x15.2 m envelope; render front (photo 1)
   and rear (photo 3) views for re-judge.

## Re-judge stage 5 — 2026-12-31

Independent re-judge (did not sculpt). Audit first: `candidate.gltf` ==
`rounds/stage-5.gltf`, byte-identical (md5
075d190dcaf245a2171693774f825109; sha256
3f28220797c1d42dc2bea899d1bd9126616c18db27de4b8b6326d387b2249b18,
matching README). Fix present in code and renders (front/east/rear
views supplied); span now 10.3 x 15.8 m (was 11.0 x 17.2 m), height
11.4 m. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
Ship-everything rule: HELD means below the bar and needing another
fix round, not withheld. Judge touched only this JUDGE.md.

| Massing | Openings | Features | Materials | Footprint | Mean | Verdict |
|---|---|---|---|---|---|---|
| 3.5 | 3.0 | 3.0 | 3.0 | 3.0 | **3.10** | **HELD** |

Evidence / identity: 1891 Queen Anne, 2.5 stories, documented 43x27 ft
(13.1x8.2 m) plan, steep gable, brick with fish-scale shingle gable
ends/upper porch, two-story front half-porch 8.5x12 ft with balcony,
round-head front window, geometric gable detail, two-story bowed 7th
Street bay with half-cone roof, west half-cone dormer, three tall thin
chimneys with iron brace rods. Identity FIRM: named "Lehman-Tunnell
House" footprint 2726cc87 at 618 Grand Ave., 1.8 m from the NRHP
point; unnamed footprint west is the neighbour. footprintProblem is
the single allowed value `wrong-shape`: the plain skewed rectangle
(10.8x15.2 m envelope) fills porch/bay notches and exceeds the
documented plan. Anchor is the footprint-ring vertex-mean, never the
NRHP point.

Stage-5 check: solid black porch infill is gone — porch is open both
levels with balcony rail, door/window behind, geometric balustrade;
bay is slimmed to a shallow bow with three narrow windows per floor;
light rear shingle gable and dark front/porch gable triangles now
differentiate the fish-scale fields; projections pulled in as claimed.

Largest remaining discrepancy: the porch arches read as dotted rows of
light voussoir studs rather than continuous arch bands, and the upper
porch opening still reads as a near-solid black panel behind the rail;
the steepened bay half-cone now reads as a pointed turret cap, and the
7th Street chimney's brace rods/coursing render as a heavy black
ladder grid. These defining Queen Anne features are present but not
yet convincing.

Regression check: no stage regression — span shrank toward the
envelope, rear gable/stoop and round-head/paired windows retained,
windows regular. Footprint fit stays 3.0: 15.8 m length still exceeds
the 15.2 m envelope (steps/stoop projecting as in reality, reconciled
in README). Next round: continuous arch bands, lighten upper-porch
opening, soften half-cone point and chimney grid.
