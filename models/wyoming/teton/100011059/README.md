---
nrhp_ref: '100011059'
name: John Clymer Residence
state: wyoming
county: Teton
city: Teton Village
address: 7255 N Rachel Way
gers_id: 4a32a75f-fb9c-40c3-ab94-647ad40e0377
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: none
footprint_evidence: top candidate 4a32a75f-fb9c-40c3-ab94-647ad40e0377 v3 (OSM+Microsoft
  ML Buildings, point-in-footprint, dist 0.0 m, 247.3 m2, height 4.88 m, score 90.0);
  irregular 23.0x20.3 m outline
lon: -110.8332431
lat: 43.58584565555556
eave_height_m: 3.7
total_height_m: 6.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100011059.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100011059.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100011059
sculpt: sculpt.py
anchor:
  lon: -110.8332431
  lat: 43.58584565555556
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  source: overture 2026-12-16.0
  version: 3
  wkb: 0103000000010000000a000000f258d87855b55bc0a36593b2fbca4540ab7e00ad54b55bc0aa1496d3f9ca45405fa5715e52b55bc05bcd3ae3fbca45401ea2766451b55bc06d1e87c1fcca45407dec2e5052b55bc0b9c903ecfeca4540b2b7393a53b55bc0f571231bfeca4540ed5921f653b55bc0ee940ed6ffca4540574c5b1256b55bc0a245b6f3fdca45403ada273655b55bc0ea8722eefbca4540f258d87855b55bc0a36593b2fbca4540
  bbox:
  - -110.8333784
  - 43.5857491
  - -110.8330928
  - 43.5859325
publishable: false
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 2.5
  - 3.0
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100011059 - John Clymer Residence

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself and `rounds/stage-5.gltf`; `candidate.gltf` equals stage 5, sha256 `69b27500ed22fb71dbcf9a76d47bfdb2f79cd7a5c879ba25deb426112662d1f5`; rounds/stage-1..3 preserved untouched). Rendered with `pipeline/manual/render_fit.py` (`render.png`, SE) and visually compared with the evidence below. No generic generator, no photo textures, no Mapillary. Index/county README/JUDGE are the coordinator's; not touched. Status: **STAGE 5 PENDING RE-JUDGE** (stage-3 judge mean 2.60 held), publishable false.

## Evidence (NPS nomination not digitized; substitute sources read)

NPS Text/Photos pdfhost returned a placeholder image 2026-12-31 (not digitized; not cached as a PDF). Substitute sources read: NPS weekly list and Teton County listing summary (1969 home and studio designed for himself by John Clymer, in the mix of Mid-century modern and Swiss chalet style popular in American ski resorts at the time) and rental listings for 7255 N. Rachel Way (great room with floor-to-ceiling stone fireplace, enormous windows, wood-panelled ceilings, two wood-burning fireplaces, primary-bedroom private balcony, stone floors). Exterior detail beyond chalet form, balcony, large glazing and stone chimneys is inferred and labelled as such.

## Match decision / footprintProblem evidence

`wyoming-matches.json` records[100011059]: top candidate 4a32a75f-fb9c-40c3-ab94-647ad40e0377 v3 (OpenStreetMap + Microsoft ML Buildings, point-in-footprint, dist 0.0 m, 247.3 m2, height 4.88 m, score 90.0); irregular 23.0x20.3 m outline. footprintProblem: `none` (single allowed value). Anchor is the footprint ring vertex-mean, unverified.

## Stages

1 Massing: exact irregular outline prism (home + studio), steep Swiss-chalet gable with broad overhangs, lower east studio-wing gable, south balcony deck, two stone chimneys. 2 Openings/features: enormous great-room glazing along the diagonal south-east outline edge, entry door, east studio windows, north bedroom windows, balcony door/rail/columns, steps. 3 Materials: horizontal wood-siding bands (clapboard texture carries the brown colour), stone foundation band, exposed rafter ends under the broad eaves, balcony brackets. Rendered SE and viewed: steep chalet roof, glazing, balcony and studio wing read.
 4 Judge gate: mean 2.60 held (massing 2.5, openings 2.5, features 2.0, materials 2.5, footprint 3.5). 5 Fix: main ridge lowered 7.4→6.1 m and overhang 0.85→0.55 m so the roof no longer dominates (Overture height 4.88 m remains unexplained and is treated as eave/mean-scale, not a verified ridge); studio roof lowered 5.6→5.0 m with larger studio glazing and siding bands on its east face; balcony rebuilt in wood tones (deck, thicker posts, top rail, heavier brackets) instead of a pale floating slab; both chimneys enlarged in pale stone with coursing bands; taller stone foundation and stronger siding/stone contrast. Exterior detail remains inferred — no photo/nomination in cache.

## Palette / heights

Brown wood siding (texture carries colour), dark chalet roof, dark glazing/stone accent. Eave 3.7 m, ridge 6.1 m stage-5 (was 7.4 m); Overture height 4.88 m is unexplained/eave-scale and not a verified ridge.

## Gaps / unmodelled complex members

Single-building listing; interior, hot tub and site/trees not modelled. No Mapillary used. Exterior detail is inferred pending the digitized nomination.

## Judge reviews

# 100011059 — John Clymer Residence — Independent Stage-3 Judge

Independent judge (did not sculpt). Read repo `SKILL.md` and building
`README.md`, and compared `render.png` (SE) against the evidence available.
The NPS nomination is **not digitized** (per README) and there are **no
Clymer files in the Wyoming NPS cache** — so this is judged against the
README's substitute-source summary only (1969 home/studio by John Clymer,
Mid-century modern / Swiss chalet mix, great room with floor-to-ceiling
stone fireplace, enormous windows, primary-bedroom balcony) and labelled
inferred, not photo-reviewed.

Verification: `candidate.gltf` == `rounds/stage-3.gltf` (sha256
`3cb2e53b9f390db97e5b7721c6dd0fecd5a4ddb5724c4ff79dd60ef2b03fbf33`, both).
`sculpt.py` `FOOTPRINTS` carries `4a32a75f-fb9c-40c3-ab94-647ad40e0377` v3.
footprintProblem: `none`.

## Scores (0–5)

| Category | Score |
|---|---|
| Massing / roof | 2.5 |
| Openings / bays | 2.5 |
| Features | 2.0 |
| Materials / color | 2.5 |
| Footprint fit | 3.5 |
| **Mean** | **2.60** |

**Verdict: FAIL — below pass bar (mean ≥3.5, no category <3, footprint ≥3);
ship with quality noted, iterate (stage 5+).**

## Evidence / largest fixes

1. **No photo/nomination evidence in cache (largest fix).** Chalet form,
   balcony, glazing and chimneys are inferred from listing prose. Obtain
   exterior photos or the digitized nomination and re-judge; a distinctive
   architect-designed house cannot pass on generic chalet cues.
2. **Roof dominates and height is unreconciled.** The render is mostly a
   broad dark roof plane with a very low eave over the glazing; modelled
   ridge 7.4 m against Overture height 4.88 m is not explained. Verify
   pitch, eave height, overhang depth and ridge against photos/Overture
   height; raise legible wall/glazing height if the roof is over-scaled.
3. **Balcony and chimneys are weak features.** The balcony is a pale
   floating slab on thin posts, partly obscuring the great-room glazing,
   and the two chimneys are small dark boxes, not the documented stone
   fireplaces/chimneys. Rebuild balcony structure/rail in wood tones and
   chimneys in stone at documented scale/position.
4. **Materials flat.** Brown siding bands barely read and there is no stone
   accent legible beyond the foundation; the irregular 23.0×20.3 m outline
   (home + studio) is not legible in the render — it reads as a plain
   rectangular chalet with a lower east wing. Strengthen siding/stone
   contrast and studio-wing identity.
5. Footprint fit is the strongest part: point-in-footprint top candidate,
   247.3 m², exact irregular outline used. Keep; deduction is for
   unverified height/form above it, not identity.

---

# Independent Stage-5 Re-judge — 2026-12-31

Independent critical re-judge (did not sculpt). Read repo `SKILL.md`,
building `README.md`, prior stage-3 judge above, and compared
`render.png` (SE) against the evidence available. The NPS nomination is
**not digitized** and there are still **no Clymer files in the Wyoming
NPS cache** — judged against the README's substitute-source summary only
(1969 home/studio by John Clymer, Mid-century modern / Swiss chalet mix,
great room with floor-to-ceiling stone fireplace, enormous windows,
primary-bedroom balcony) and labelled inferred, not photo-reviewed.

Verification: `candidate.gltf` == `rounds/stage-5.gltf` (sha256
`69b27500ed22fb71dbcf9a76d47bfdb2f79cd7a5c879ba25deb426112662d1f5`, both;
stage-3 hash differs). footprintProblem: `none`.

## Scores (0–5)

| Category | Stage 3 | Stage 5 |
|---|---:|---:|
| Massing / roof | 2.5 | 3.0 |
| Openings / bays | 2.5 | 2.5 |
| Features | 2.0 | 2.5 |
| Materials / color | 2.5 | 3.0 |
| Footprint fit | 3.5 | 3.5 |
| **Mean** | **2.60** | **2.90** |

**Verdict: HELD — below pass bar (mean ≥3.5, no category <3, footprint
≥3); ship with quality noted, iterate. Weak evidence blocks a pass.**

## Evidence / largest fixes

1. **No photo/nomination evidence in cache (largest fix, unchanged).**
   Chalet form, balcony, glazing and chimneys remain inferred from
   listing prose. A distinctive architect-designed house cannot pass on
   generic chalet cues, however much the render improved. Obtain
   exterior photos or the digitized nomination and re-judge.
2. **Roof still dominates; height still unreconciled.** Lowering the
   ridge 7.4→6.1 m and overhang 0.85→0.55 m helps, but the render is
   still mostly a broad dark roof plane over a low, shadowed wall/glazing
   band, and modelled ridge 6.1 m against Overture height 4.88 m remains
   unexplained (treated as eave/mean-scale, not verified). Verify pitch,
   eave and ridge against photos.
3. **Balcony/chimneys improved, still weak.** The balcony is now wood-
   toned with thicker posts/rail/brackets instead of a pale floating
   slab, but it still floats in front of and partly obscures the
   great-room glazing. Both chimneys are larger and pale, yet read as
   small striped/capped boxes on the ridge, not the documented
   floor-to-ceiling stone fireplaces/chimneys at scale.
4. **Materials/studio identity:** siding/stone contrast and studio-wing
   glazing are stronger, but the studio east siding bands read as
   horizontal slats/louvers at the glazing edge, and the irregular
   23.0×20.3 m home+studio outline still reads largely as a rectangular
   chalet with a lower east wing. Footprint fit stays the strongest
   part (point-in-footprint top candidate, 247.3 m², exact irregular
   outline); deduction is for unverified form/height above it.

## Regression check

Net improvement, with two legibility regressions to note: chimney
coursing bands make the chimneys read striped rather than as stone mass,
and the strengthened studio siding bands read as louvers — complexity
added without photo evidence. Balcony structure no longer floats as a
pale slab (fix), but still obscures glazing. No category score fell.
