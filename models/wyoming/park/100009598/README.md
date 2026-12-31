---
nrhp_ref: '100009598'
name: American Legion Hall
state: wyoming
county: Park
city: Powell
address: 324 East 1st Street
gers_id: 7a324ced-6299-41c8-a184-3bcfc9118fed
status: held
held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues; provisional: supplied match was Greybull hall ~55km away, reassigned
  to named Homesteader Museum footprint; nomination not posted, substitute photos
  only'
footprint_problem: wrong-building
lon: -108.7555928
lat: 44.7525271
eave_height_m: 4.6
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100009598.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100009598.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100009598
sculpt: sculpt.py
anchor:
  lon: -108.75559275384616
  lat: 44.7525271
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  footprint_source: overture 2026-12-16.0 (local extract overture-wy-00039.json, named
    'Homesteader Museum')
  footprint_version: 1
  footprint_wkb_hex: 0103000000010000000e000000d66ebbd05c305bc0dd42572250604640d66ebbd05c305bc031ff32294f6046406089acda5a305bc031ff32294f6046406089acda5a305bc03013a001506046404ac3dfe558305bc03013a001506046404ac3dfe558305bc0e9d66b7a5060464014234be658305bc0fe1afff45560464031c0f4ac5a305bc0fe1afff45560464031c0f4ac5a305bc05d37a5bc566046408fd662015d305bc0c877cebb566046408fd662015d305bc00a53ef04566046408e4358e85e305bc00a53ef04566046408e4358e85e305bc0dd42572250604640d66ebbd05c305bc0dd42572250604640
  bbox:
  - -108.7557927
  - 44.7524158
  - -108.7554259
  - 44.752647
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality
    noted, iteration continues; provisional: supplied match was Greybull hall ~55km
    away, reassigned to named Homesteader Museum footprint; nomination not posted,
    substitute photos only'
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
publishable: false
---

# 100009598 - American Legion Hall

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself and copies it to `rounds/stage-5.gltf`; stages 1–3 frozen as judged, stage 5 = candidate, hash-verified). Rendered SE with `pipeline/manual/render_fit.py` (`render.png`) and visually compared with the evidence photos. No generic generator, no photo textures. JUDGE.md not edited by the fixer. Status: **HELD (judge 2.60), stage-5 fix pending re-judge**, publishable false.

## Evidence (nomination not posted online; published photos viewed)

NPS pdfhost Text/Photos for 100009598 returned a 1,965-byte placeholder PNG, not a PDF (checked 2026-12-30; placeholder deleted from cache, not treated as evidence). Form is from published photos viewed in the shared Wyoming NPS cache (`100009598-photo1.jpg` Cody Yellowstone, `100009598-photo2.jpg` winter street view) and listing notices: American Legion log community hall built 1933-34 at 324 East 1st Street, Powell, now the Homesteader Museum; large single-story log hall, steep gabled roof with ridge running E-W, east gable end with museum sign, long south roof slope with two small vents, south cross-gable entry projection with sign and steps/ramp, small multi-pane windows, horizontal log walls. Mapillary: no panoramas within 300 m (checked via custom connector), so no Mapillary imagery used.

## Match decision / footprintProblem evidence

**The supplied match is the wrong building.** `wyoming-matches.json` records[100009598] point (-108.054209, 44.490572) and top candidate `1de664f0-8c12-409d-a027-652f5e4e14d6` (named "American Legion Hall, Post 32;American Legion Hall", score 134.5, point-in-footprint) are in **Greybull, Big Horn County** — that is the separately listed American Legion Hall, Post 32 (14000386, 130 N. 5th St., Greybull), roughly 55 km from Powell. The NRHP point itself is wrong for this record; the Park County listing coordinates are about 44.7527, -108.7557 (Powell). Searching the local Overture extract `overture-wy-00039.json` found the named **"Homesteader Museum"** footprint `7a324ced-6299-41c8-a184-3bcfc9118fed` v1 (OpenStreetMap, entertainment) at (-108.75562, 44.75253), 30.1 x 25.8 m stepped outline — the 324 East 1st Street building. That footprint was used. footprintProblem is the single value `wrong-building`, recording the supplied match failure; the reassigned footprint's identity is firm by name + address, but its stepped outline (south entry projection, north strip) is OSM-traced and unverified against the nomination. Anchor is the footprint ring vertex-mean (closing vertex excluded), never the NRHP point.

## Stages

1 Massing: stepped footprint prism to 4.6 m eave, main E-W gable roof to 9.2 m ridge, south cross-gable entry projection. 2 Openings/features: south entry door + sign band, south hall windows, east/west gable windows, north windows, entry steps. 3 Materials/refinement: horizontal log-course shadow bands, dark corner posts, two south-slope roof vents, entry sign ledge. Rendered SE with `pipeline/manual/render_fit.py` and viewed: east gable, long south slope, entry projection and log banding read against the photos.

## Palette / heights

Tan-brown horizontal logs (lightened stage 5), grey-brown shingle roof, dark trim/sash, light sign boards. Heights photo-estimated: eave 4.6 m, main ridge 9.2 m (no Overture height on the reassigned footprint).

## Stage 5 fix round (pending re-judge)

Judge HELD 2.60 fixes applied: south hall wall now largely blank log with one wide low horizontal multi-pane window and a door near the east end (invented tall south windows removed); east gable carries a light sign board high up (dark border, lettering line, no text) with only a small low horizontal opening (tall centred window removed); entry sign is likewise a light board, not a dark band; the north strip of the stepped footprint is roofed as a lean-to (inferred later-addition reading, unverified) with windows on its north face; entry ramp with rails replaces steps alone; log walls lightened toward tan-brown; two south-slope vents kept. Eave 4.6 m / ridge 9.2 m retained as photo-estimated and unverified — no nomination to check pitch against. footprintProblem remains the single value `wrong-building`.

## Gaps / unmodelled

Nomination Section 7/photos unavailable online — interior, rear (north) elevation detail, exact window counts on north/west, and any additions are inferred from the footprint and two published views. Museum signage text, flagpoles, outdoor exhibits (Bever Homestead, caboose) not modelled. Judge should weigh the wrong-building match history and missing nomination.

## Judge reviews

# Judge review — 100009598 American Legion Hall (Powell)

Independent judge: a separate agent who did not sculpt this model.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
Ship-everything rule noted: HELD means below the bar and needing another
fix round, not withheld. A provisional / substitute-photo model is not
passed on appearance alone.

## Scores (0–5)

- Massing/roof: 3.0
- Openings/bays: 2.0
- Features: 2.5
- Materials/color: 3.0
- Footprint fit: 2.5
- **Mean: 2.60**
- **Verdict: HELD**

## Evidence checked

Nomination not posted online: NPS Text/Photos are placeholders, not a
nomination, so there is no Section 7 or nomination photo set to judge
against. Evidence actually viewed: README.md, sculpt.py, render.png, and
the substitute published photos in the shared Wyoming NPS cache
(`100009598-photo1.jpg`, `100009598-photo2.jpg`) showing the log hall /
Homesteader Museum at 324 East 1st Street, Powell — east gable end with
museum sign, long south roof slope with two small vents, south
cross-gable entry wing, horizontal log walls. Candidate verified equal
to stage 3: `candidate.gltf` and `rounds/stage-3.gltf` are identical
(sha256 90ab2d3fa21e8b2b0f2ba20f29805145205d5267d53cb0879e7b03d87976fff7).

## Identity check

PROVISIONAL / substitute-photo identity. The supplied match was the
wrong building: the Greybull American Legion Hall, Post 32 (14000386),
about 55 km away. The model was reassigned to the named "Homesteader
Museum" Overture footprint `7a324ced-6299-41c8-a184-3bcfc9118fed` at
324 East 1st Street, Powell, which is firm by name and address, but the
stepped outline is OSM-traced and unverified against any nomination,
and the anchor is unverified. That reassignment is correctly recorded,
but it does not cure the missing nomination: form rests on two
published exterior views, so this cannot PASS on appearance.

footprintProblem (single allowed value): `wrong-building`

## Largest remaining discrepancy

The openings contradict the substitute photos on the two elevations
that are actually documented. The model puts three tall windows on the
south hall wall east of the entry projection and a tall centred window
plus a small gable window on the east gable; both photos show the south
wall largely blank log with one door near the east end and one wide,
low, horizontal multi-pane window, and the east gable carrying the
museum sign high up with only a small horizontal opening low on it.
Invented tall south/east windows make the documented facades read as a
different, more regularly fenestrated hall. The broad main roof over
the ~20 m-deep prism also reads shallower and heavier than the steep
gable in the photos, and the north strip of the stepped footprint is
left as an unroofed prism at eave height.

## Specific fixes for next round

1. Obtain the nomination (SHPO / NPS digitization request) or further
   dated photos of all elevations before treating any bay rhythm as
   verified; keep the provisional/substitute-photo flag until then.
2. South elevation: remove the invented tall windows; model the door
   near the east end and the single wide horizontal window shown in
   both photos, with the entry-wing door/sign arrangement as photographed.
3. East gable: remove the tall centred window; place a sign board high
   on the gable and the small low horizontal opening; do not render the
   sign as a dark window-like band.
4. Reconcile roof pitch/depth and the north footprint strip with the
   photos and footprint — roof the strip or document it as a later
   addition, and check eave 4.6 m / ridge 9.2 m against the gable
   proportions in the photos.
5. Lighten the log walls toward the tan-brown logs in the photos
   (render/model brown is too dark and saturated); keep the two
   south-slope vents, which are correct, and add the entry ramp/rails
   rather than steps alone if the photos remain the evidence.

Judge touched only this JUDGE.md; sculpt.py and README.md were not edited.

## Re-judge (stage 5)

Independent re-judge: a separate agent who did not sculpt or fix this
model. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
Ship-everything rule noted: HELD means below the bar and needing another
fix round, not withheld. A provisional / substitute-photo model is not
passed on appearance alone.

Evidence checked: prior JUDGE.md (2.60 HELD), README.md stage-5 notes,
sculpt.py stage-5 code, and render.png, against the substitute-photo
evidence as recorded in the prior review (nomination not posted online;
NPS Text/Photos are placeholders; two published views of the log hall /
Homesteader Museum at 324 East 1st Street, Powell). Candidate verified
equal to stage 5: `candidate.gltf` and `rounds/stage-5.gltf` are
identical (sha256
3c880042bf02151e5b3edea83dac86f4e46dab26cf80f2022dceed055ab6875c),
and differ from the frozen stage 3.

Identity check: still PROVISIONAL / substitute-photo. The supplied
match was the wrong building (Greybull American Legion Hall, Post 32,
14000386, ~55 km away); the model sits on the named "Homesteader
Museum" Overture footprint `7a324ced-6299-41c8-a184-3bcfc9118fed` at
324 East 1st Street, Powell, firm by name and address, but the stepped
outline and anchor remain unverified against any nomination. That
evidence base cannot PASS on appearance, however much the documented
facades improved.

footprintProblem (single allowed value): `wrong-building`

Regression check: the stage-5 fixes are real and no regression found —
south hall wall is now largely blank log with one wide low horizontal
multi-pane window and a door near the east end (invented tall south
windows gone); east gable carries a light sign board high up with only
a small low horizontal opening (tall centred window gone); entry sign
is a light board, not a dark band; the north footprint strip is roofed
as a lean-to instead of an unroofed prism; entry ramp with rails
replaces steps alone; log walls lightened in the glTF palette
([0.63, 0.48, 0.33]); the two correct south-slope vents are kept.
Eave 4.6 m / ridge 9.2 m remain photo-estimated and unverified, as
honestly labelled.

### Scores (0–5)

- Massing/roof: 3.0
- Openings/bays: 3.0
- Features: 3.0
- Materials/color: 3.0
- Footprint fit: 2.5
- **Mean: 2.90**
- **Verdict: HELD**

### Largest remaining discrepancy

The evidence ceiling, not the modelling: with no nomination and only
two published exterior views, the north/west elevations, the lean-to
reading of the north strip, the roof pitch over the ~20 m-deep prism,
and the stepped OSM-traced outline are all inferred, and the broad
main roof still reads shallower and heavier than the steep gable in
the photos. Until the nomination (SHPO / NPS digitization) or dated
photos of all elevations are obtained, this stays provisional and
below the bar — footprint fit 2.5 alone blocks a PASS.

Re-judge touched only this JUDGE.md; sculpt.py and README.md were not
edited.
