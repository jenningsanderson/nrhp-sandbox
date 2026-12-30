---
nrhp_ref: 06001248
name: Fisk, Robert and Elizabeth, House
state: montana
county: Lewis and Clark
city: Helena
address: 319 N. Rodney St.
gers_id: bb0ba44d-3e99-4917-aba3-054748655028
status: finished
publishable: true
held_reason: null
lon: -112.03294478947369
lat: 46.58741396842105
eave_height_m: 4.12
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/06001248.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/06001248.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/06001248
quality:
  verdict: finished
  held_reason: null
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
package: stages.html (zip/S3, not in git)
---

# Fisk, Robert and Elizabeth, House — NRHP 06001248 (Lewis and Clark tranche D rebuild)

Bespoke sculpt from scratch in `sculpt.py` (stages: 1 massing,
2 openings/features, 3 refinement). `candidate.gltf` is stage 3;
iterations 1/2/3 are renders via `pipeline/render_gltf_png.py`.
Not published: `models-by-gers/` and the county `index.yaml` are untouched.

- GERS: `bb0ba44d-3e99-4917-aba3-054748655028`
- Anchor (sculpt origin): lon -112.03294478947369, lat 46.58741396842105 — verified
  footprint-ring vertex mean from `models/montana/lewis_and_clark/footprints.json`
  (footprint source: conflation/montana-review-queue.json); footprint WKB decoded from
  the same registry in `sculpt.py`. Never the NRHP point.
- Heights: eave 6.6 m, total 9.6 m. TEXT-ONLY (Photos PDF not digitized). Eave 6.6m/ridge 9.6m inferred from two stories + attic; Overture ML height 4.12m set aside.
- Materials: Cream clapboard (placeholder colour, text-only), dark imitation wood-shake roof/shingle band, stone foundation, dark glass.
- Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/06001248.pdf
  · Photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/06001248.pdf
  · Asset: https://npgallery.nps.gov/AssetDetail/NRIS/06001248

## Evidence (county index materials.evidence / old manual docstring, evidence only)

> "two-story building with a large attic making up an unfinished third level"
> "roofline is hipped toward the front, rear and sides. There are protruding gabled bays on the west, south and east sides"
> "siding separating the 1st and 2nd floor is decorative shingle siding"
> "front entry to the building faces west and includes a covered porch that is held up by four round columns"
> "North of the entry porch is a large bay window, 9' wide and 3' deep"
> "south side if the building is curved, resembling a turret bay"
> "rear elevation(east) of the building features, the two-story hipped kitchen wing"

## Improvements by stage

Stage 1 main hip-roof block + kitchen wing + turret bay + gabled bays. Stage 2 west/north porches with columns, 8ft door+sidelights, bay window, fenestration, chimneys. Stage 3 shingle band, foundation, balustrade rails, attic dormers.

## Gaps / labelled inference

- TEXT-ONLY: no photos; colours and exact window counts are labelled inference.
- Nine ridges/ten valleys simplified to main hip + gabled bays/dormers.
- Complex 18-pt footprint approximated inside its extent; porch/bay wall lines inferred.

## Judge reviews

# 06001248 Fisk, Robert and Elizabeth, House — independent blind critical judge (stage 4)

- Sculptor: d17596af-251b-4edc-a79d-4338d74b9f23
- Judge: 188c6d7c-979f-44d1-ae55-f89a9674aee7 (different agent; blind — sculptor README/self-assessment not read)
- Evidence: nomination text/photo where digitized (labelled text-only/not-digitized where not), county index evidence, candidate.gltf bounds (21.0x16.6m bbox, h9.9m; 1342 tris), sculptor iteration 3, judge-rendered iteration 4 (judge) (4 views).
- Rubric (each /5): Footprint fit, Massing/form, Roof, Facade/openings, Identity/materials/detail.
- Pass bar: footprint >= 3, no category < 3, mean >= 3.5.

| Footprint | Massing | Roof | Facade | Identity | Mean | Verdict |
|---|---|---|---|---|---|---|
| 3.5 | 4.0 | 3.5 | 3.5 | 3.5 | 3.60 | **PASS** |

Text-only (Photos PDF not digitized), judged against nomination description. Two-story-plus-attic Late Victorian massing, hipped roof with protruding gabled bays, curved turret bay, wrap porch on round columns, decorative shingle band carried around, and two chimneys all read in the judge views. Windows are sparse and chimney material reads dark blue-grey rather than brick, but no category falls below the bar.

**Largest fix:** Densify/correct window placement per elevation and give chimneys brick material (non-blocking).
