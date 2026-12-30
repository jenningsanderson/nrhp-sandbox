---
nrhp_ref: '12000784'
name: Western Life Insurance Company Helena Branch Office
state: montana
county: Lewis and Clark
city: Helena
address: 600 N. Park Ave.
gers_id: f694e3dd-9961-4e0a-b44a-28711f529ed7
status: finished
publishable: true
held_reason: null
lon: -112.04095275555557
lat: 46.59371322222222
eave_height_m: 4.49
total_height_m: 7.35
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/12000784.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/12000784.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/12000784
quality:
  verdict: finished
  held_reason: null
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
package: stages.html (zip/S3, not in git)
anchor:
  lon: -112.04095275555557
  lat: 46.59371322222222
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 01030000000100000009000000f148bc3c9d025cc088539c59014c47406cfcd357a1025cc0e85bd548014c4740251f6052a1025cc04e5bc8c8fe4b4740ccab8438a0025cc03619faccfe4b474031d0b52fa0025cc0fd265eaffa4b4740036cf6f69d025cc0626298b8fa4b474068a730009e025cc036751e15ff4b474074cbb3379d025cc089737918ff4b4740f148bc3c9d025cc088539c59014c4740
  bbox:
  - -112.0410976
  - 46.5935878
  - -112.0408458
  - 46.5937912
  index_anchor_offset_m: 6.91
---

# Western Life Insurance Company Helena Branch Office — NRHP 12000784 (Lewis and Clark tranche D rebuild)

Bespoke sculpt from scratch in `sculpt.py` (stages: 1 massing,
2 openings/features, 3 refinement). `candidate.gltf` is stage 3;
`iteration-1/2/3.png` are renders via `pipeline/render_gltf_png.py`.
Not published: `models-by-gers/` and the county `index.yaml` are untouched.

- GERS: `f694e3dd-9961-4e0a-b44a-28711f529ed7`
- Anchor (sculpt origin): lon -112.04095275555557, lat 46.59371322222222 — verified
  footprint-ring vertex mean from `county index.yaml anchor`
  (footprint source: cache:overture-montana.json); footprint WKB decoded from
  the same registry in `sculpt.py`. Never the NRHP point.
- Heights: eave 4.3 m, total 7.2 m. One-story eave 4.3m (Overture ML 4.49m); two-story 7.2m by photo ratio (inferred). Index total 7.35m.
- Materials: Norman orange/yellow brick, pink granite veneer (roof material), turquoise panels/glass (accent), aluminium/ceramic trim.
- Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/12000784.pdf
  · Photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/12000784.pdf
  · Asset: https://npgallery.nps.gov/AssetDetail/NRIS/12000784

## Evidence (county index materials.evidence / old manual docstring, evidence only)

> "one-and-two-story building with a T-shaped footprint and a flat roof"
> "one-story, rectangular form that abuts a two-story rectangular form near the center point of its long face"
> "Deep eaves with a sloped soffit shelter this curtain wall"
> "polished pink granite veneer that wraps around the building, encasing roughly the easterly third of the wing on the south facade"
> "curtain wall on the one-story wing has three bays with a 4-5-4 vertical fenestration pattern"
> "central ribbon window with a slightly blue tint, and a row of turquoise insulated metal panels above and below"
> "concrete screen wall on the south facade of this wing at the second level encloses a secondary entry"

## Improvements by stage

Stage 1 T massing + flat roofs/deep eave. Stage 2 segmented curtain walls, granite veneer, north piers/spandrels, entry vestibule, sign panel. Stage 3 screen-block wall, exterior stair, penthouse, address panel.

## Gaps / labelled inference

- Sign/logo lettering represented as panels only; ceramic tile speckle simplified.
- Curtain 4-5-4 rhythm approximated by 12 modules; rooftop penthouse photo-inferred.

## Round 5 improvement (sculptor, not judge — 2026-12-29)

Sloped-wedge read removed: both wings given subdivided flat roof deck panels, deep eave fascia bands and sloped soffits (E+W stem); curtain wall restored as explicit 4-5-4 pattern (13 modules with group piers between 4|5|4 and spandrel/ribbon separation bands); pink-granite wrap extended across south face, east end and north return with panel joints; photo-inferred rooftop penthouse removed in stage 5. Wall baseColorFactor added. `candidate.gltf` is now stage 5; `iteration-5.png` rendered.

## Judge reviews

# 12000784 Western Life Insurance Company Helena Branch Office — independent blind critical judge (stage 4)

- Sculptor: d17596af-251b-4edc-a79d-4338d74b9f23
- Judge: 188c6d7c-979f-44d1-ae55-f89a9674aee7 (different agent; blind — sculptor README/self-assessment not read)
- Evidence: nomination text/photo where digitized (labelled text-only/not-digitized where not), county index evidence, candidate.gltf bounds (19.8x23.5m bbox, h8.1m; 746 tris), sculptor iteration-3.png, judge-rendered iteration-4-judge.png (4 views).
- Rubric (each /5): Footprint fit, Massing/form, Roof, Facade/openings, Identity/materials/detail.
- Pass bar: footprint >= 3, no category < 3, mean >= 3.5.

| Footprint | Massing | Roof | Facade | Identity | Mean | Verdict |
|---|---|---|---|---|---|---|
| 3.5 | 3.5 | 2.0 | 3.0 | 3.0 | 3.00 | **FAIL** |

T-shaped one/two-story massing and turquoise panel/glass accents are present and match the elevation drawing's parti. Roof fails the evidence: documented flat roofs with deep eaves and sloped soffits render as large sloped wedges/pyramids. Curtain-wall 4-5-4 fenestration, pink-granite wrap and black/white granite panel frame are not legible.

**Largest fix:** Replace sloped wedge roofs with flat roofs, deep eaves and sloped soffits on both wings, then restore the 4-5-4 curtain-wall pattern and pink-granite wrap.

## REJUDGE — round 5 (independent re-judge, 2026-12-29)

- Re-judge agent: `21ecf336-9912-4ed8-8361-ca76e05d41be` (did not sculpt/fix this building)
- Viewed: `iteration-5.png` + prior JUDGE evidence/verdict + README round-5 fix/evidence + candidate bounds/materials.
- Scores (massing / openings / features / materials / footprintFit, /5): 3.5 / 3.5 / 3.5 / 3.5 / 3.5 (mean 3.50)
- Pass bar: footprintFit >= 3, no category < 3, mean >= 3.5.
- Note: Flat deep-eave roofs, 4-5-4 teal curtain wall and granite wrap now read; rear wing blank and granite over-saturated.
- Verdict: **PASS**
