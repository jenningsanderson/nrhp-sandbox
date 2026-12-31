---
nrhp_ref: '100009595'
name: St. Andrew's Episcopal Church
state: wyoming
county: Fremont
city: Atlantic City
address: 90 East Forbes Street
gers_id: 006c4450-bcf1-4827-9d9e-b82a047f0ba3
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; provisional: nomination not digitized, substitute photos only;
  tower-at-west orientation mirror risk, hall extent unverified'
footprint_problem: wrong-shape
lon: -108.73067275
lat: 42.4976095
eave_height_m: 3.9
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100009595.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100009595.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100009595
sculpt: sculpt.py
anchor:
  lon: -108.73067275
  lat: 42.4976095
  method: footprint-ring-vertex-mean
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 4
  footprint_wkb_hex: 01030000000100000005000000834d9d47c52e5bc0649291b3b03f4540bb2a508bc12e5bc02f51bd35b03f4540793bc269c12e5bc0691b7fa2b23f45405aa0dd21c52e5bc09e5c5320b33f4540834d9d47c52e5bc0649291b3b03f4540
  bbox:
  - -108.730791
  - 42.497565
  - -108.730555
  - 42.497654
publishable: false
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality
    noted, iteration continues; provisional: nomination not digitized, substitute
    photos only; tower-at-west orientation mirror risk, hall extent unverified'
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100009595 - St. Andrew's Episcopal Church

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself). Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix; stage 4 was the independent judge round, mean 3.0 HELD, see `JUDGE.md`); `candidate.gltf` equals stage 5 (hash-verified). Rendered with `pipeline/manual/render_fit.py` (SW, substitute-photo viewpoint) to `render.png` and visually compared. No generic generator, no photo textures, no Mapillary. Status: **PENDING-REJUDGE** (stage 5), publishable false.

## Evidence (NPS not digitized; substitute evidence labelled)

**The NPS Text and Photos PDFs are not-digitized placeholders** (fetched 2026-12-30 to the shared Wyoming NPS cache; both are 1,965-byte PNGs), so Section 7 could not be read. Substitute evidence, labelled as such: Episcopal Diocese of Wyoming church page (https://www.episcopalwy.org/region-6/standrews-atlanticcity — original log church first built 1912; consecrated 1913 per Wyoming News) and two substitute photos viewed and cached in the shared NPS cache as `100009595-substitute-erenow-2000.jpg` (Aug 2000, via erenow.org) and `100009595-substitute-wyomingtales-1977.jpg` (1977, via wyomingtalesandtrails.com). They show: one-story horizontal-log nave, white corner boards and window trim, stone foundation, dark shingled gable roof, white clapboard centre entry tower on the front gable with red door, raised stair with railings, open belfry with bell under a **gabled cap** (1977 photo; gable end over the door) with cross, tall rectangular side windows with wide white frames, front windows flanking the tower, white clapboard front gable, and a brick chimney toward the rear slope. No ramp is shown in either photo. The photos show the tower end and **one** long side only: window count on that side and tower-end orientation are provisional, and far-side/rear openings are undocumented.

## Match decision / footprintProblem evidence

footprintProblem: **wrong-shape**. Top candidate 006c4450 accepted: point-in-footprint, dist 0, 18.8×8.2 m E-W rectangle matching a long nave plan at the NRHP point/address. It is a plain ML rectangle: the protruding entry tower/stair are not in the outline (modelled at the west gable from the substitute photos; orientation provisional — if the digitized nomination later shows the tower at the east end, the model must be mirrored), and the 18.8 m length may include a rear fellowship-hall extension not separable in the outline. Anchor = ring vertex-mean, unverified.

## Stages

1. Massing: log nave walls, E-W gable roof, white clapboard entry tower.
2. Openings/features: tall side/front/rear windows, red tower door, raised stair, open belfry with posts/bell/cap/cross, brick chimney, ramp.
3. Materials/refinement: stone foundation band, log shadow courses, white corner boards/eave trim, stair railings.
5. Judge fix (mean 3.0 HELD): belfry cap changed pyramidal → **gabled** per the 1977 substitute photo (white gable ends, ridge E-W); log walls darkened to the photos' brown-black (coloured clapboard texture, reads dark in render) against white tower/corner boards; **invented mirrored symmetry removed** — far-side (north) side windows and centred rear window deleted, photographed side modelled south with orientation provisional, far-side/rear openings omitted as undocumented (not asserted absent); **undated access ramp removed**; wide white window-frame backings added; white clapboard front gable added; chimney toned from saturated red to weathered dark brick tone. Render (SW) viewed against substitute photos: dark log nave, white tower/frames, red door, gabled belfry cap read correctly.

## Palette / heights

Dark horizontal log, white clapboard tower/trim, red door, dark shingle roof. Eave 3.9 m, ridge 6.8 m, belfry cap 9.05 m, cross 10.0 m — photo-estimated from substitute photos.

## Gaps / unmodelled complex members

No digitized nomination: exact window count, tower orientation (modelled west, provisional — mirror if the nomination shows east), far-side/rear openings (omitted, undocumented), fellowship-hall extent, and any contributing secondary resources are unverified. Re-check against the nomination when NPS digitizes it. No Mapillary used (substitute photos show the form; Mapillary would not resolve orientation against the nomination).

## Judge reviews

# Independent Judge — 100009595 St. Andrew's Episcopal Church, Atlantic City

Independent critical judge; I did not sculpt this model. Judged 2026-12-30
from cached evidence only (no new NPS fetch, no Overpass): the cached
NPS Text and Photos PDFs are both 1,965-byte not-digitized
placeholders, so Section 7 could not be read; substitute evidence as
labelled in the README (Episcopal Diocese of Wyoming page — original
log church built 1912 — and the two cached substitute photos,
erenow.org Aug 2000 and wyomingtalesandtrails.com 1977, both viewed),
plus `README.md`, `sculpt.py`, and `render.png`.

Candidate verification: `candidate.gltf` is byte-identical to
`rounds/stage-3.gltf` (sha256
`d7e20301701f0a1119c77191067c9b4499b301cb03f1386f93a3ade049071c01`);
stages 1 and 2 have distinct hashes, so the stage progression is real.

## Evidence and identity

The substitute photos agree on the form: one-story horizontal-log
nave, dark logs with white corner boards and window trim, stone
foundation, dark shingled gable roof, white clapboard centre entry
tower on the front gable with a red door, raised stair with railings,
open belfry with bell under a cap with cross, tall rectangular side
windows with white frames, front windows flanking the tower, brick
chimney toward the rear slope. The model reproduces that form
convincingly in the SW render.

But identity-in-detail is **provisional**: with no digitized
nomination, nothing confirms which gable end carries the tower (the
model puts it at the west end), the window count per side, whether
the 18.8 m footprint length includes a rear fellowship-hall
extension, or whether there are contributing secondary resources.
The two substitute photos show the tower end and one long side only;
orientation against the footprint/address is unverified, and if the
nomination later shows the tower at the east end the model must be
mirrored. This must not pass on appearance.

footprintProblem: `wrong-shape` (single value: plain ML rectangle
18.8 × 8.2 m; the protruding entry tower/stair are not in the outline
and are modelled outside it at the west gable; possible
fellowship-hall extent not separable). Anchor is the ring
vertex-mean, unverified.

## Scores

| Category | Score / 5 | Basis |
| --- | ---: | --- |
| Massing | 3.5 | Log nave, E-W gable roof, and white entry tower proportions match the substitute photos; docked because tower-end orientation is provisional, the 18.8 m length may fold in a fellowship hall, and heights (eave 3.9 m, ridge 6.8 m, cross 10.0 m) are photo-estimated from two views. |
| Openings | 3.0 | Tall side windows, front windows flanking the tower, red tower door, and a rear window are the right types in the right places; the count (four per side, mirrored) is invented from partial views, sash/frame detail is plain dark rectangles without the photos' white frames reading, and the far side is undocumented. |
| Features | 3.0 | Raised stair, railings, open belfry with posts/bell/cross, and brick chimney present; the belfry cap is modelled pyramidal where the 1977 photo shows a gabled cap, the access ramp is a post-2000 addition asserted without a dated source, and the chimney is an oversaturated red block. |
| Materials | 3.0 | White clapboard tower/trim and red door read correctly; the nave renders pale grey with shadow courses where the photos show dark brown-black horizontal logs — log material is suggested by banding, not colour. Stone foundation is a dark band. |
| Footprint | 2.5 | Wrong-shape ML rectangle, tower/stair protrusion outside the outline, tower orientation provisional, possible fellowship-hall length folded in, anchor unverified, secondary resources unknown without the nomination. |
| **Mean** | **3.0** | |

## Verdict

**HELD — does not pass.** Ship honest with this quality recorded;
`publishable` should remain false and the held reason should keep
"NPS nomination not digitized, substitute evidence only; tower
orientation provisional."

Pass bar: mean ≥ 3.5, no category < 3, footprint ≥ 3. This model
fails mean (3.0) and footprint (2.5). Even a better-looking church
could not pass until the nomination (or an equivalent sourced
record) confirms orientation, window count, and what the footprint
length contains.

## Largest discrepancy

Evidence, not detailing: the model's most consequential choice —
tower at the west gable — rests on two substitute photos and an
undigitized nomination. If that orientation is wrong, the model is a
mirror image of the listed building, and nothing in the current
evidence can rule that out.

## Other discrepancies

- Belfry cap: pyramidal in the model, gabled in the 1977 substitute
  photo (the 2000 photo is ambiguous at its resolution).
- Log walls render pale grey; photos show dark logs with white
  corner boards as the dominant contrast.
- Four mirrored side windows per side and a centred rear window are
  asserted symmetry the two photos do not establish.
- Access ramp modelled as fact; neither substitute photo shows it
  (2000 shows stair only), and no dated source is cited.
- Window white frames, a strong photo feature, do not read in the
  render; windows are dark slabs.
- Chimney colour oversaturated relative to the weathered brick in
  the 2000 photo.

## Fixes (in priority order)

1. Obtain the nomination when NPS digitizes it (or a sourced site
   plan/aerial) and confirm tower-end orientation, window count,
   fellowship-hall extent, and any secondary resources; mirror the
   model if the tower is at the east end. Record the confirming
   source in the README.
2. Re-derive openings from confirmed elevations; remove mirrored
   far-side/rear windows unless evidenced; give windows readable
   white frames.
3. Change the belfry cap to the gabled form in the 1977 photo (or
   document a later replacement); date or remove the ramp.
4. Darken log walls to the photos' brown-black so log vs white
   clapboard contrast reads; tone the chimney brick down.
5. Verify anchor/orientation against the confirmed building, not the
   NRHP point.

## Regression / detail check

No stage regression found: stage 1 massing → stage 2
openings/features → stage 3 materials is monotonic and candidate
equals stage 3. Generic detail check flags invented symmetry (four
mirrored side windows, centred rear window) and detail asserted
beyond evidence (ramp, pyramidal cap) where orientation evidence is
missing. Silhouette check: tower + open belfry + cross over a long
log nave is the right silhouette in the abstract; which end of the
footprint it belongs on is exactly what is unverified.

## Re-judge (stage 5)

Independent re-judge; I did not sculpt or fix this model. Judged from
README, sculpt.py, render.png, and the stage-4 judge record above.
Candidate verification: `candidate.gltf` is byte-identical to
`rounds/stage-5.gltf` (sha256
`a74bcc733e8c2017ebde909d303d0402820dfc5c69f5668c5b8be2fd35716ab6`),
distinct from stages 1–3.

Identity: St. Andrew's Episcopal Church, Atlantic City — log nave,
white clapboard entry tower/belfry, red door. NPS nomination still
not digitized; substitute photos only. Tower orientation (modelled
west), window count, far-side/rear openings, and fellowship-hall
extent remain **provisional**; must not pass on appearance.
footprintProblem: `wrong-shape` (single value allowed; plain ML
rectangle, tower/stair protrusion outside outline).

| Category | Score / 5 | Basis |
| --- | ---: | --- |
| Massing | 3.5 | Nave/tower proportions match substitute photos; orientation provisional, 18.8 m length may include fellowship hall, heights photo-estimated. |
| Openings | 3.0 | Photographed-side tall windows with white frames and red door now read; far-side/rear openings honestly omitted but undocumented, count provisional. |
| Features | 3.5 | Gabled belfry cap per 1977 photo, stair/railings/bell/cross/chimney present, undated ramp removed. |
| Materials | 3.5 | Dark brown-black log walls now contrast white tower/trim as in photos; chimney toned; tower renders beige-white. |
| Footprint | 2.5 | Wrong-shape rectangle, tower outside outline, orientation/anchor unverified, secondary resources unknown. |
| **Mean** | **3.2** | |

### Verdict

**HELD — does not pass.** Pass bar: mean ≥ 3.5, no category < 3,
footprint ≥ 3. Fails mean (3.2) and footprint (2.5). Provisional
identity caps the verdict until the nomination confirms orientation
and openings; publishable remains false.

### Largest remaining discrepancy

Evidence: tower-at-west-gable rests on substitute photos with no
digitized nomination — if wrong, the model is mirrored. Far-side/
rear openings and fellowship-hall extent are likewise unverified.

Per-fix regression/detail check: gabled cap — correct silhouette,
no regression; darkened logs — contrast restored, no detail loss;
mirrored far-side/rear windows removed — invented symmetry gone,
honest omission; ramp removed — no undated assertion; white frames
and front gable added without multiplying openings; chimney toned.
No stage regression; candidate == stage-5 verified above. Next:
confirm against digitized nomination/site plan, mirror if needed.
