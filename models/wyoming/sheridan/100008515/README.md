---
nrhp_ref: '100008515'
name: First Congregational Church
state: wyoming
county: Sheridan
city: Sheridan
address: 101 West Works St.
gers_id: b6fe9edb-6a90-405a-a559-8efb3e86f2ad
status: held
lon: -106.95755866666667
lat: 44.7961477
eave_height_m: 7.6
total_height_m: 20.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100008515.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100008515.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100008515
  substitute: https://historicwyoming.org/profiles/first-congregational-united-church-of-christ/
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues; rematched to footprint centred on published location; nomination
    not digitized, zones/heights inferred from outline + one photo
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -106.95755866666667
  lat: 44.7961477
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0 local extract, rematched stage 5 (see below);
    county index update owed
  footprint_version: 2
  footprint_wkb_hex: 01030000000100000007000000b79ca62a48bd5ac0473eaf78ea654640986082644bbd5ac00b822271ea654640f163cc5d4bbd5ac0e4767984e46546405322895e46bd5ac008f13790e46546409afffc6346bd5ac083b8bc83e9654640587d642948bd5ac09afa8a7fe9654640b79ca62a48bd5ac0473eaf78ea654640
  bbox:
  - -106.9577407836914
  - 44.79603576660156
  - -106.95740509033203
  - 44.79621887207031
publishable: false
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; rematched to footprint centred on published location; nomination
  not digitized, zones/heights inferred from outline + one photo
---

# 100008515 - First Congregational Church

Bespoke `sculpt.py`, clean standalone, no arguments, builds stage 5
exactly to `candidate.gltf`; `rounds/stage-5.gltf` is a hash-identical
copy (md5 147dc0706a8f93da374c5fa33bc1e275). `render.png` re-rendered
from the substitute-photo viewpoint (NE, facing south across Works:
tower left/east, nave gable centre, annex right/west) and visually
compared. No generator/photo textures. JUDGE.md/index/county files
untouched this round.

## Evidence
**NPS Text/Photos not digitized** (placeholder returned 2026-12-30);
match-file NRHP point misplaced ~11 km west, zero candidates. Substitute
labelled evidence: Alliance for Historic Wyoming profile + photo viewed
(1911 brick Gothic Revival, asymmetrical massing, peaked roofs, lancet/
stained-glass windows, large buttresses, crenelated entry tower; photo:
tall narrow corner tower, pale louvered belfry lancet, stone banding,
arched entry with tympanum, steep gabled nave front with large lancet
and round window, lower side annex), St. Peter's nomination (southeast
of St. Peter's on Works St, brick, corner entry tower, large stained-
glass units, horizontal stone banding, square massing; Works St bounds
St. Peter's parcel on the south), NPS weekly list (101 West Works St,
listed 2023-01-03), church's own 100 W Works St address and published
location 44.79623,-106.957558.

## Match decision / footprintProblem
**Stage-5 rematch:** stage-3 footprint 61977569 (anchor
-106.95560,44.79614) lies ~160 m east of the published location, east
of Main St, and cannot be 100/101 W Works. Overture 2026-12-16.0
footprint **b6fe9edb v2** (24.2x20.1 m, height 8.32 m) is centred on
the published location on the south side of W Works; its outline step
(north front protruding west, recessed east) matches tower-at-NE-corner
recessed behind the nave front in the photo. Adopted in `sculpt.py`
FOOTPRINTS/GERS/anchor. **County index still carries 61977569 and must
be updated by the coordinator** (index edits were out of scope).
footprintProblem: wrong-shape/merged at stage 3; stage 5 identity is
defensibly located but tower/nave/annex zones and heights remain
inferred from outline step + one photo, anchor unverified.

## Stages / stage-5 fixes
Stages 1-3 as before (stage 3 HELD, mean 2.40: massing 2.5, openings
2.0, features 2.5, materials 3.0, footprint 2.0). Stage 5 addresses
the judge's largest discrepancy (identity/footprint) by the rematch
above, and the other discrepancies: tower re-proportioned tall/narrow
(6.2 m wide, 20.0 m) with large pale louvered belfry lancets + slats
north/east, arched entry + tympanum, three stone bands, stepped
buttresses, crenellations all edges; nave made a steep gable front
(eave 7.6 m, ridge 12.8 m) with dominant large lancet into the gable,
round window, flanking lancets, gable cross; annex reduced to a lower
west block (5.0 m eave, hip roof) with regular lancets, replacing the
stage-3 huge south/east flat slabs and unsupported small windows.
Red brick, dark roofs, blue-grey stained glass, pale louvers/trim.

## Regression / detail check
Openings regular and subdivided (lancet rhythm on annex/nave sides, no
irregular overlaps); silhouette checked against photo (crenelated
tower, no spire/finial, gable cross only, no dormers/chimneys added);
all massing inside the b6fe9edb outline, only evidenced eaves, steps,
buttress faces flush to outline, and window offsets project; no
unevidenced complexity added. South-wall lancets are regular inferred
openings, labelled as such in sculpt.py.

## Gaps
No nomination Section 7; interior/organ/annex plan unmodelled; tower/
nave proportions and heights photo-estimated; address 100 (church) vs
101 (NRHP) W Works noted, identity rests on published location +
outline/photo convergence, not parcel records; index GERS update owed.

## Judge reviews

# 100008515 — First Congregational Church — Stage 3 Judge Review

Independent judge: separate critical judge, not the sculptor. Ship-everything/honest-quality rules apply: held models ship with scores recorded; a hold is not withholding.

Identity: merged
footprintProblem: wrong-shape

## Evidence summary
NPS Text/Photos not digitized; match-file point was ~11 km west with zero candidates. Substitute Alliance for Historic Wyoming profile/photo and St. Peter's nomination mention: 1911 brick Gothic Revival, asymmetrical massing, peaked roofs, lancet/stained glass, large buttresses, crenelated entry tower at street corner, gabled nave front with large lancet, lower side annex; address given as both 101 and 100 W. Works St. Candidate verified byte-identical to rounds/stage-3.gltf (md5 2ab53d8d57a87d283794cf358a57b644).

## Scores
| Category | Score |
|---|---:|
| Massing | 2.5 |
| Openings | 2.0 |
| Features | 2.5 |
| Materials | 3.0 |
| Footprint | 2.0 |
| Mean | 2.40 |

Verdict: HELD

Pass-bar assessment: FAIL — mean 2.40 vs required >=3.5; categories below 3: Massing, Openings, Features, Footprint; footprint 2.0 vs required >=3. Provisional/reassigned/merged identity, inferred form, unmodelled principal resources, or footprint fit <3 cannot be passed on component appearance.

## Largest discrepancy
Merged, reassigned footprint with inferred zoning: GERS 61977569 (38.6x30.6 m) came from a local extract, not match candidates, and tower/nave/annex zones were inferred from outline steps plus one photo. The model therefore cannot establish that this outline, split this way, is the church rather than church-plus-neighbours/annex accretions.

## Other discrepancies
- Tower is squat and wide with a red crenelated cap, whereas the photo shows a tall, narrow corner tower with large louvered lancet, stone banding and entry arch — the model's tower openings are barely visible.
- Nave reads as a broad hipped/pyramidal roof block; the steep gabled front and dominant large lancet window from the photo are not legible, and buttresses are minimal.
- South/east annexes become huge flat-roofed brick slabs dominating the composition, with small rectangular windows unsupported by evidence.

## Fixes
- Verify identity/address (100 vs 101 W. Works) and footprint in latest Overture with parcel/imagery; separate church from annex/neighbour mass or keep merged held.
- Re-proportion tower narrower/taller with louvered lancet, arched entry and stone banding per photo; make nave a steep gable front with large lancet.
- Reduce/re-evidence annex massing and openings; do not present inferred annex slabs as documented form.

## Re-judge (stage 5)

Independent critical re-judge: separate judge, did not sculpt or fix this model. Candidate verified hash-identical to `rounds/stage-5.gltf` (md5 `147dc0706a8f93da374c5fa33bc1e275`). Read README, stage-3 judge review, `sculpt.py`, and `render.png` against the cached substitute evidence (NPS Text/Photos not digitized; Alliance for Historic Wyoming profile/photo, St. Peter's nomination mention, published church location). No new NPS fetch.

Identity: provisional rematch — Overture footprint b6fe9edb v2 (24.2x20.1 m) centred on the published location (44.79623,-106.957558) south of W. Works St, replacing the stage-3 footprint ~160 m east of Main St. The location/outline-step/photo convergence is defensible and a clear improvement, but it is not verification: no nomination Section 7, no parcel record, 100 vs 101 W. Works unresolved, anchor unverified, county index still carries the old GERS, and tower/nave/annex zones and all heights are inferred from one outline step plus one photo. Identity is therefore assessed honestly as not yet established to pass standard.
footprintProblem: unsure-match

| Category | Score |
|---|---:|
| Massing | 3.0 |
| Openings | 3.0 |
| Features | 3.0 |
| Materials | 3.5 |
| Footprint | 2.5 |
| Mean | 3.00 |

Verdict: HELD

Pass-bar assessment: FAIL — mean 3.00 vs required >=3.5; Footprint 2.5 is below 3 (required >=3, and no category may be below 3). A provisional rematch with inferred zoning cannot be passed on component appearance, however much the front elevation now resembles the photo. Ship-everything/honest-quality applies: held, with scores recorded.

## Largest remaining discrepancy

Unverified identity and inferred internal zoning. The model fills the whole b6fe9edb outline with three full-depth zones (tower east, nave centre, annex west, nave/annex each ~19.7 m deep) derived from the north-front outline step and a single substitute photo; nothing in the cached evidence establishes those zone boundaries, the annex roof form/depth, or the 20.0 m tower / 12.8 m nave ridge heights. The sculpt docstring also still describes a "lower east side annex" while the model places the annex west — that east/west contradiction in the evidence record must be resolved, not left in the file. Until the nomination (when digitized), parcel/imagery, or a second viewpoint confirms this outline split this way is the church, the footprint fit stays below the pass bar.

Improved / regressed per stage-5 fix:
- Footprint rematch to b6fe9edb: improved — centred on the published location, plausible size, outline step matches the recessed tower front; stage-3 east-of-Main footprint was untenable. Not fully resolved (see above; index update still owed by coordinator).
- Tower re-proportioned tall/narrow with pale louvered belfry lancets, slats, stone bands, arched entry/tympanum, stepped buttresses, crenellations: improved — now legible against the photo in render; no spire/finial invented.
- Nave steep gable front with dominant lancet, round window, flanking lancets, gable cross: improved — reads as the photo's gabled front, replacing the stage-3 hipped block.
- Annex reduced to a lower west block with regular lancets: improved over the stage-3 flat slabs, but the hip roof and full-depth extent remain inferred, and south annex windows switch to plain rectangles without evidence.
- Regressed / new concerns: one nave east lancet (v=-2.6) sits on the wall shared with/inside the tower zone, i.e. an internal, invisible opening; south-wall lancets are regular inferred openings presented in the same visual language as documented ones (labelled in sculpt.py only).

Regression / detail check: openings are regular and evenly spaced with no irregular overlaps on the visible fronts; silhouette matches the photo (crenelated tower, gable cross only, no dormers/chimneys/spire added); massing stays inside the outline apart from evidenced steps/eaves/buttress faces. Detail is not over-complicated for a Gothic Revival church, but regular square/rectangular south annex windows and the internal east lancet are detail errors. Pale triangular wedges across windows in render.png appear to be painter-sorter artifacts, not geometry, and were not scored as form.

Next fixes:
- Verify identity with parcel records / dated imagery / the nomination when digitized; update the county index GERS from 61977569 to b6fe9edb and resolve 100 vs 101 W. Works and the east-vs-west annex contradiction.
- Evidence or soften the inferred zones: annex depth/roof form, nave depth, and tower/nave heights from a second viewpoint or measured source; label inferred south openings in the README as plainly as in sculpt.py.
- Remove the internal nave-east lancet behind the tower; make south annex windows lancets or evidence the rectangular form.
