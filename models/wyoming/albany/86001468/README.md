---
nrhp_ref: '86001468'
name: Vee Bar Ranch Lodge
state: wyoming
county: Albany
city: Laramie
address: 2087 WY 130
gers_id: 646104a3-4dee-4dba-b0a1-0c891ef589ed
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; lodge only of ranch complex; identity by L-plan fit, provisional
footprint_problem: one-of-several
footprint_evidence: top candidate 646104a3 (34.0 m from NRHP point, 299.8 m2, OSM+Microsoft
  ML Buildings, score 15.5, polygon-overlap 0.32) L-shaped outline bbox 21.3x21.0
  m = long E-W lodge block plus north-west back-addition protrusion, matching the
  documented lodge + 20 ft back addition + dog-leg plan; barns/cabins/workshed are
  the other candidates west of it
lon: -106.0121386
lat: 41.2972882
eave_height_m: 6.4
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001468.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001468.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001468
sculpt: sculpt.py
anchor:
  lon: -106.0121386
  lat: 41.2972882
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  source: overture 2026-12-16.0
  version: 5
  wkb: 01030000000100000007000000dbe5b6d8c8805ac0b3b3e89d0aa6444048f0d0c1c4805ac084d3275e0aa644402a7b01acc4805ac0a64176830da64440d6b8ed31c7805ac0f96de3aa0da644407682a21ec7805ac0f8054f7c10a644405e3a9cafc8805ac06979799510a64440dbe5b6d8c8805ac0b3b3e89d0aa64440
  bbox:
  - -106.0122587
  - 41.2971914
  - -106.0120039
  - 41.2973811
publishable: false
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues; lodge only of ranch complex; identity by L-plan fit, provisional
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86001468 - Vee Bar Ranch Lodge

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself plus `rounds/stage-1..3.gltf` unchanged and `rounds/stage-5.gltf`; `candidate.gltf` equals stage 5, sha256-verified). Rendered with `pipeline/manual/render_fit.py` (`render.png`, SW/looking-west; NE and NW back views also rendered and checked) and visually compared with the nomination photos. No generic generator, no photo textures, no Mapillary. Index/county README/JUDGE are the coordinator's; not touched. Status: **PENDING RE-JUDGE** (stage 5 fix round after HELD 3.10), publishable false.

## Evidence (nomination Section 7 + addendum read; photos viewed)

Text+Photos fetched to shared Wyoming NPS cache 2026-12-30; Section 7 and continuation sheet read, photos viewed (lodge looking west with two-story porch, SW bay and brick chimney; lodge looking NE at the back/north side with shed porch and brick chimney; barns, cabins, workshed, loading chute and corrals also viewed). Main lodge: 1901 hand-hewn log first floor (single dovetail, chinking covered with wooden slats), 1911 frame second story with plank and shingle exterior, gable roof over the whole structure with asphalt shingles, modern 20 ft back addition and one-story dog-leg addition (kitchen/dining/storage, non-contributing) with foundation and exterior brick chimney, double-hung 2/2 windows with plain surrounds frequently paired on the first floor and evenly spaced along the sides, small three-sided bay window on the SW corner (1911), two-story balustraded porch with simple square posts and stick half-wall on both levels under a hipped porch roof, small square ventilation window centred in the shingled gable end, back porch with shed roof and corner entrance. Sliced-log walk, fences and trees are site features, not modelled.

## Match decision / footprintProblem evidence

`wyoming-matches.json` records[86001468] top candidate 646104a3-4dee-4dba-b0a1-0c891ef589ed v5 (OpenStreetMap + Microsoft ML Buildings, 299.8 m2, score 15.5) is 34.0 m from the NRHP point with polygon-overlap 0.32; its L-shaped outline (bbox 21.3x21.0 m) is a long E-W block with a north-west protrusion, matching the documented lodge plus back/dog-leg additions, while the other candidates are the barns/cabins/workshed of the district west of it. Identity rests on plan fit and overlap, not name -- flagged for the judge. At stage 3 the back addition was modelled shallower than the NW protrusion; stage 5 extends it to the L-outline extent (see Stage 5), which fills the footprint but does not by itself confirm the identity. Because the district has 5-6 contributing buildings plus corrals/structures and only the lodge is modelled, footprintProblem is the single allowed value `one-of-several`. Anchor is the footprint ring vertex-mean, unverified.

## Stages

1 Massing: two-story lodge block with gable roof, one-story back (north-west) addition, north shed-porch strip, three-sided SW bay with pyramid cap. 2 Openings/features: two-story balustraded porch across the west gable end (decks, square posts, rails both levels, hipped porch roof), gable vent, paired first-floor and single second-floor 2/2 windows on the south front, bay and front door, east gable and north back windows, addition windows, back-porch corner door, exterior brick chimneys at both ends. 3 Materials: log/frame storey band, foundation and eave trim, corner boards. Render (SW, matching the looking-west lodge photo) viewed and iterated twice (porch moved into the west end of the footprint so it reads open, solid half-wall panels removed, palette/window colour corrected): porch, bay, chimney and paired windows read against the photo; clapboard texture carries the log/shingle colour.

## Stage 5 (judge fix round)

Per JUDGE.md fixes: back/dog-leg addition extended north to v=9.8 m, filling the NW L-outline protrusion (outline max v=10.27; total modelled N-S extent now ~21.4 m incl. bay vs 21.0 m outline bbox), with hip roof, windows/door on north/west/east faces; the north shed strip rebuilt as an open back porch (deck, square posts, stick rail, pitched shed roof, corner door in the main north wall) instead of a solid slab; two-story porch given a real hipped roof pitch (6.2 -> 7.95 m) with fascia, denser stick half-walls plus mid-rails and side half-walls on both levels, dark decks; chimneys shrunk to 0.85 m photo scale -- west stack tight to the gable inside the porch, east stack exterior at the east end ground-to-above-ridge as in the looking-NE photo; materials separated -- warm log first floor with horizontal courses vs dark shingle/plank second story and gable ends with shingle courses, asphalt roof, brick-red chimneys; bay given three-sided glazing and a steeper cap. Embedded FOOTPRINTS and ring-vertex-mean anchor unchanged; identity remains plan-fit only, unconfirmed. Pending re-judge.

## Palette / heights

Stage 5: warm brown log first floor (clapboard texture carries the colour), dark grey-brown shingle second story/gables and asphalt roof, brick-red chimneys/sash accent, pale trim/porch posts. Heights photo-estimated: eave 6.4 m, ridge 9.2 m, chimneys 10.0 m.

## Gaps / unmodelled complex members

Barns, sheep shed, two guest cabins, workshed/outhouse, corrals, stock chute and fences unmodelled; exact porch extent (west end only vs wrap) is inferred from photos, not surveyed; back-addition depth now follows the outline protrusion rather than the documented 20 ft, so its roof form/depth remain inferred. No Mapillary needed; NPS photos were sufficient.

## Judge reviews

# JUDGE — 86001468 Vee Bar Ranch Lodge (Albany County, WY)

Independent judge (did not sculpt), stage 3, 2026-12-30. Evidence:
nomination Section 7 + addendum and Photos viewed from NPS cache
(`86001468-Text.pdf` / `86001468-Photos.pdf`, sheet incl. lodge
looking west, lodge looking NE/back, barns, cabins, workshed and
corrals), `render.png`, README and `sculpt.py` inspected for hidden
elevations. No sculpt/README edits; only this JUDGE.md written.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
Ship-everything: HELD = below bar / iterate, not withheld.
Complex-partial (one-of-several) is flagged separately and is not by
itself the reason for the verdict.

Hash verified: `candidate.gltf` = `rounds/stage-3.gltf`,
sha256 `b938e3d38e380d956075a687befe0183a0b2bb0a3526e2256886b42e1ce0ee66`.

## Scores (0-5)

| Massing/roof | Openings/bays | Features | Materials/color | Footprint fit | Mean | Verdict |
|---|---|---|---|---|---|---|
| 3.0 | 3.5 | 3.5 | 3.0 | 2.5 | 3.10 | **HELD** |

## Identity / footprintProblem

Identity by L-plan fit only — flagged separately from geometry:
candidate `646104a3-4dee-4dba-b0a1-0c891ef589ed`, low match score
15.5, 34.0 m from NRHP point, polygon-overlap 0.32, no name
convergence. The L-shaped outline (bbox 21.3 x 21.0 m; long E-W block
plus north-west protrusion) matches the documented lodge + 20 ft back
addition + dog-leg plan, and the other candidates are the district's
barns/cabins/workshed west of it, so the lodge identification is
plausible but not confirmed. footprintProblem: `one-of-several` —
lodge only of a district of 5-6 contributing buildings plus corrals.
Footprint fit is below bar on its own: the modelled back addition is
shallower than the NW protrusion and total modelled N-S extent
(~17.6 m incl. bay) falls well short of the 21.0 m outline bbox, so
the model will sit inset from its GERS outline to the north. Anchor
ring-vertex-mean, unverified.

## Evidence summary

Section 7 + addendum: 1901 hand-hewn log first floor (single
dovetail, chinking covered with wooden slats), 1911 frame second
story in plank/shingle, gable roof over the whole structure with
asphalt shingles, modern 20 ft back addition and one-story dog-leg
addition with exterior brick chimney, 2/2 double-hung windows
frequently paired on the first floor and evenly spaced along the
sides, small three-sided bay on the SW corner (1911), two-story
balustraded porch with simple square posts and stick half-wall on
both levels under a hipped porch roof, small square ventilation
window centred in the shingled gable end, back porch with shed roof
and corner entrance. Render (SW) shows the two-story porch across
the west gable end, SW bay, brick chimneys, paired first-floor and
single second-floor south windows.

## Largest remaining discrepancy

Footprint/identity geometry: the L-plan that is the sole basis for
identifying this footprint is not actually filled — the NW back
addition is modelled shallower than the outline protrusion and the
north shed-porch strip is a low invented-looking slab, so the model
does not occupy the L outline it claims. Within the model, the
hipped porch roof renders as a flat oversailing slab, the west brick
chimney is an overscale slab masking the gable/porch junction, and
log first floor vs frame/shingle second story are one flat dark
brown with only a trim band between them.

## Specific fixes (next round, in order)

1. Resolve footprint: model the back/dog-leg additions to the L
   outline extent (or evidence why the protrusion is tracing slack
   with a measured plan); re-verify identity against address/plan
   before treating the match as confirmed.
2. Porch: give the hipped porch roof real hip pitch and photo
   proportion, stick half-wall panels legible on both levels, posts
   and decks not merging into pale slabs.
3. Shrink/reposition west chimney to photo scale and placement;
   check east chimney evidence in the NE/back photo.
4. Separate materials: hand-hewn log + slat-covered chinking below,
   plank/shingle frame above, asphalt roof; bay with proper
   three-sided glazing and cap.
5. Re-render from the looking-west and looking-NE photo viewpoints,
   including the back addition and shed porch.

## Re-judge (stage 5)

Independent re-judge (did not sculpt), 2026-12-31. Audit first:
`candidate.gltf` == `rounds/stage-5.gltf`, byte-identical, sha256
`5b6f45a6e5d2cf73bc5fe22b463233ff5fe3231cb1b182cba1a7d0ac9d9be4e1`.
Evidence: nomination Section 7 + continuation re-read this pass from
NPS Text PDF (district of five contributing buildings plus corral
system/stock chute; lodge 1901 hand-hewn log first floor with
slat-covered chinking, 1911 frame plank/shingle second story, gable
roof over the whole structure, modern 20 ft back addition and
one-story dog-leg addition, foundation and exterior brick chimney,
2/2 double-hung windows frequently paired on the first floor and
evenly spaced along the sides, small three-sided SW bay, two-story
balustraded porch with square posts and stick half-wall on both
levels under a hipped porch roof, small square vent centred in the
shingled gable end, back porch with shed roof and corner entrance;
guest cabins, barns/sheep shed and outhouse are the other members).
Photos not extractable here, so no new photo claim is made. Also
`render.png` (SW/looking-west) viewed, `sculpt.py` and README
inspected for hidden elevations and stage-5 changes. Pass bar:
mean >= 3.5, no category < 3, footprint fit >= 3. Ship-everything:
shipped either way; HELD = below bar / iterate, not withheld.
Provisional complex-partial coverage is not passed on appearance
alone.

Identity / footprintProblem: identity PROVISIONAL, unchanged —
candidate `646104a3-4dee-4dba-b0a1-0c891ef589ed`, low match score
15.5, 34.0 m from NRHP point, polygon-overlap 0.32, no name
convergence; identification rests on L-plan fit (long E-W block plus
north-west protrusion vs documented lodge + back/dog-leg additions)
with the district's other buildings as the remaining candidates.
footprintProblem: `one-of-several` (single allowed value; lodge
only of the district, barns/cabins/workshed/corrals unmodelled).
Anchor is the footprint ring vertex-mean, unverified, never the
NRHP point.

| Massing/roof | Openings/bays | Features | Materials/color | Footprint fit | Mean | Verdict |
|---|---|---|---|---|---|---|
| 3.5 | 3.5 | 3.5 | 3.5 | 2.5 | 3.30 | **HELD** |

What improved: back/dog-leg addition extended to fill the NW
L-outline protrusion (modelled N-S extent now ~21.4 m incl. bay vs
21.0 m outline bbox, up from ~17.6 m); north shed strip rebuilt as
an open back porch with deck, posts, stick rail, shed roof and
corner door in code; two-story porch given real hip pitch, denser
stick half-walls with mid/side rails and dark decks, all legible in
the render; chimneys shrunk to 0.85 m; warm log first floor with
horizontal courses now separates from the dark shingle second story
and gables; bay has three-sided glazing.

Largest remaining discrepancy: footprint/identity, not appearance.
Filling the L outline does not confirm this footprint is the lodge,
and the fill itself now contradicts the text: the modelled back
addition runs ~9.6 m deep from the main block, well beyond the
documented 20 ft (6.1 m) back addition, so stage 5 may be modelling
tracing slack or another structure as lodge fabric — the very
protrusion that is the sole basis for the identification. Within
the model, the dark second story and asphalt roof still merge into
one tone, the west chimney remains a prominent slab at the
porch/gable junction, and the gable vent is not legible in the
render.

Regression check (stage 3 -> 5): no geometry regression or
over-complication — porch, bay, paired windows and storey
separation all improved, windows stay regular. The regression risk
is evidentiary: asserting the full protrusion as the addition
hardens a provisional match. Next round: independent identity
evidence (address/plan/aerial or named source, not outline fill),
reconcile addition depth with the documented 20 ft, and separate
upper-storey shingle tone from roof tone.
