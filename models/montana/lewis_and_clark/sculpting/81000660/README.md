# Montana State Capitol Building — NRHP 81000660 (Lewis and Clark tranche D rebuild)

Bespoke sculpt from scratch in `sculpt.py` (stages: 1 massing,
2 openings/features, 3 refinement). `candidate.gltf` is stage 3;
`iteration-1/2/3.png` are renders via `pipeline/render_gltf_png.py`.
Not published: `models-by-gers/` and the county `index.yaml` are untouched.

- GERS: `cebd2e6b-4ecf-428c-ad83-4131d3daec4a`
- Anchor (sculpt origin): lon -112.01842927222222, lat 46.585727311111114 — verified
  footprint-ring vertex mean from `models/model-anchors.json`
  (footprint source: cache:overture-montana.json); footprint WKB decoded from
  the same registry in `sculpt.py`. Never the NRHP point.
- Heights: eave 20.5 m, total 48.77 m. NRHP heights: wings 90ft=27.43m, copper dome 160ft=48.77m. Eave 20.5m wing cornice by proportion.
- Materials: Sandstone/granite ashlar walls, dark wing roofs, copper-patina dome/statue (glass shares accent), pale stone trim/colonnades.
- Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000660.pdf
  · Photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000660.pdf
  · Asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000660

## Evidence (county index materials.evidence / old manual docstring, evidence only)

> "Neoclassical sandstone (1909 granite wings), five blocks, wings 90 ft, copper dome 160 ft"
> "north Ionic portico + 35 ft stair, semicircular radiating window, oeils-de-boeuf, rusticated ground floor"
> "pavilion colonnades on 1909 wings, platform pediments, half-domes, Liberty statue, rear pediment + glass foyer"
> "Text says five portico columns; Photos pp.1,3 show four freestanding columns - modeled four"

## Improvements by stage

Stage 1 five-block massing, wing hips, drum+dome+lantern silhouette. Stage 2 portico columns/pediment/radiating window, podium+stair, regular bay windows, rear glass foyer. Stage 3 rustication/string courses/cornices, pavilion colonnades+pediments, oeils-de-boeuf, half-domes, drum colonnade, Liberty statue to 48.77m.

## Gaps / labelled inference

- Portico column count conflict (text five vs photos four) — four modelled, flagged.
- Window counts regularized per zone, not counted bay-by-bay; MONTANA frieze lettering/heraldry not modeled.
- Stair projects slightly beyond footprint polygon (real feature); grounds/statuary/auxiliary buildings excluded.
- Glass shares copper-patina accent (4-material writer).

## Round 5 improvement (sculptor, not judge — 2026-12-29)

PRIORITY FIX: wing and central-block pitched/hipped roofs replaced with flat parapet roofs (subdivided flat deck panels + parapet/entablature bands); continuous colonnades restored on both wing facades (N+S, 9 columns each with entablature/podium), central portico columns strengthened with wider entablature, rusticated ground-floor courses on wings+central, larger regular bay windows; detached teal rear foyer solid DELETED and spurious half-domes DELETED (central copper dome/drum/lantern/Liberty retained). Wall baseColorFactor added. `candidate.gltf` is now stage 5; `iteration-5.png` rendered.
