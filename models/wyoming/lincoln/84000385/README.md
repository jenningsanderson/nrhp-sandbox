---
nrhp_ref: '84000385'
name: Lincoln County Courthouse
state: wyoming
county: Lincoln
city: Kemmerer
address: Sage and Garnet Sts.
gers_id: e30f567a-dc53-4e63-a95c-fb455bcd6fd7
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -110.54020751499999
lat: 41.79254679
eave_height_m: 8.0
total_height_m: 15.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000385.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000385.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000385
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -110.54020751499999
  lat: 41.79254679
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 0103000000010000001500000062e41bc091a25bc047448c3276e5444056d7a19a92a25bc01c0126ba78e54440a9bb575293a25bc02e86bc2f78e54440209095a993a25bc06984c83379e544409c919ca795a25bc04c4343b577e54440015aa95695a25bc0707b82c476e54440bf95911f96a25bc05e865a2e76e54440ba933e6395a25bc02a1dacff73e544406b4ce37297a25bc054a2917472e544403d16365e95a25bc02836d5496ce544409d83674293a25bc0f7ab00df6de5444062e17f8692a25bc0580229b16be544405cdf2cca91a25bc004bc163e6ce544402dff6b8a91a25bc0345a58816be544406304f97e8fa25bc04b96ee096de54440a52199c48fa25bc0e66e21d96de54440e613c31f8fa25bc05c7171546ee544400ab9f71590a25bc02b85402e71e544400413c9a18fa25bc0a2597e8571e54440a41b615191a25bc0d55a988576e5444062e41bc091a25bc047448c3276e54440
  bbox:
  - -110.5404937
  - 41.7923433
  - -110.5399856
  - 41.7927613
publishable: false
---

# 84000385 - Lincoln County Courthouse

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 3 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photo. No generic generator, no photo textures. Index/county README are the
coordinator's; not touched here. Status: **PENDING-JUDGE**.

## Evidence (nomination Section 7 read; photos viewed)

1925 neoclassical courthouse, modified cruciform plan, multicoloured brick + poured concrete, high raised basement (concrete as large stone blocks, paired 1-over-1 windows, water table), 1-story main floor, polygonal dome with Statue of Justice, large east portico with 6 Doric columns on square piers, triglyph/metopes frieze, anthemion cornice, stepped brick parapet with concrete caps, stained-glass transoms, molded concrete labels, 3 slightly pitched deck-on-hip roofs with stained-glass skylights, concrete extension at back/west to new office building. Photos: dark brick parapet front with round seal, light entablature, low polygonal dome, statue.

## Match decision

Top candidate accepted: exact Overture name, cruciform outline 1185 m2 matching modified-cruciform description (N/S wings, long west arm incl. connector); point-in 287 m2 rectangle rejected as the newer west office building, 1686 m2 ML outline rejected as merged oversize. Footprint fit good in plan; west arm may include non-historic connector (footprintProblem note for coordinator). Anchor unverified.

## Stages

1. Massing: principal volumes/roof forms from Section 7 dimensions and footprint outline.
2. Openings/features: documented doors/windows/bays and identity features.
3. Materials/refinement: bands, foundation/plinth, steps, trim details. Candidate = stage 3, PENDING-JUDGE.

## Palette / heights

Multicoloured dark-red brick, light poured-concrete basement/trim/entablature, dark asphalt-shingle dome/hip roofs, bronze statue. Basement to 2.6 m, entablature 8.0 m, parapet 9.6-10.2 m, dome 14.1 m, statue 15.4 m (photo proportion).

## Gaps

- Heights without documented values are photo-proportion estimates, labelled above.
- Anchor unverified; footprint-fit evidence in Match decision for coordinator index/footprintProblem handling.

## Stage 5

Stage 5 fix (2026-12-30, addressing JUDGE.md largest discrepancy first):
dome rebuilt smaller on a pilastered drum with eave ring and a human-silhouette
Statue of Justice (robe, torso, head, scales beam + pans) on a platform, replacing
the cone finial; east portico deepened with thicker Doric columns, larger square
piers, triglyph/metope frieze and anthemion cornice row; west connector/new-office
arm lowered and plain grey concrete with flat slab and plain windows, no historic
brick parapet/entablature; stepped parapets with concrete caps on E/N/S, seal in
square ornament panel, paired basement and main windows with concrete labels/sills
and stained-glass transoms, deck-on-hip roofs with flat decks and skylights.
Render re-shot from the east-front photo viewpoint. Status: **PENDING-REJUDGE**.

## Judge reviews

# JUDGE — 84000385 Lincoln County Courthouse

Independent judge (not the sculptor), 2026-12-30. Very critical pass per repo
SKILL.md judge loop. Evidence: nomination Section 7 (cache Text PDF/txt) and
Photos viewed; render.png and sculpt.py inspected. No sculpt.py/README edits.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Ship-everything
rule applies: HELD means below bar / iterate, not withheld.

## Scores (0-5)

| Massing/roof | Openings/bays | Features | Materials/color | Footprint fit | Mean | Verdict |
|---|---|---|---|---|---|---|
| 2.5 | 3.0 | 2.0 | 3.0 | 3.5 | 2.80 | **HELD** |

## Identity check (separate from geometry)

STRONG — exact Overture name, cruciform outline matches modified-cruciform plan. West arm may include non-historic connector/new office building: footprint-content flag, not identity doubt. Anchor unverified.

## Evidence summary

Section 7 + addendum: 1925 neoclassical courthouse, modified cruciform, multicoloured brick + poured concrete, high raised basement (concrete as large stone blocks, paired 1-over-1 windows, water table), one-storey main floor, polygonal dome with Statue of Justice, large east portico with six Doric columns (two on square piers), triglyph/metope frieze, anthemion cornice, stepped brick parapet with concrete caps and seal, stained-glass transoms, moulded concrete labels, three slightly pitched deck-on-hip roofs with stained-glass skylights, concrete west extension/connector to new office building. Photos viewed: dark brick parapet, light entablature, low polygonal dome, statue, deep portico.

## Largest discrepancy

The identity features fail: polygonal dome renders as a cream/black star with no readable Statue of Justice, and the west connector/new-office arm is modelled as a full-height historic brick wing under a flat black slab, while the east portico is too shallow with thin columns.

## Regression / detail check

Regression/detail: stage-3=candidate; triglyphs/seal/caps in code are illegible in render. Basement paired windows modelled as single wide openings; no stained-glass transoms/labels/skylights; parapet is uniform band, not stepped (except east); roofs are flat dark slabs, not deck-on-hip; dome drum radius 5.6 m dominates roof. Silhouette check fails on statue (cone, invisible) — statue must not read as finial/spire.

## Specific fixes (next round, in order)

1. Rebuild dome as low polygonal dome on drum with eave ring and a human-silhouette Statue of Justice on platform, visible in render.
2. Deepen east portico, thicken six Doric columns, square piers, entablature with triglyphs/metopes and anthemion cornice.
3. Differentiate west connector/new-office arm (lower/plain concrete) from historic cruciform; do not give it historic brick/parapet treatment.
4. Stepped parapets with concrete caps on E/N/S, round seal, paired basement windows, stained-glass transoms + concrete labels, deck-on-hip roofs with skylights.

## Re-judge (stage 5)

Independent re-judge (not sculptor/fixer), 2026-12-30, very critical pass per
SKILL.md. Evidence: nomination Section 7 and photos viewed from NPS cache,
stage-5 render.png viewed (render artifacts — triangulation/shading — not
counted as geometry), rounds/stage-5.gltf = candidate.gltf verified.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

| Category | Score |
|---|---|
| Massing / roof | 3.0 |
| Openings / bays | 3.5 |
| Features | 3.0 |
| Materials / color | 3.0 |
| Footprint fit | 3.5 |
| **Mean** | **3.20** |

Verdict: HELD

Identity flag: STRONG identity, no identity doubt; footprint-content flag remains — west arm includes non-historic connector/new-office arm, now differentiated in grey concrete. Anchor unverified.

Improved/regressed: Improved vs stage 3 (2.80 → 3.20): dome/statue, portico, west-arm differentiation, paired openings all addressed; no regression found. Still below pass bar.

## Largest remaining discrepancy

The roofs and parapet still flatten the silhouette: the three deck-on-hip roofs read as vast flat dark slabs (skylights are black rectangles, no hip pitch reads), and the stepped east parapet is far lower and less stepped than in the photos, where it rises well above the portico entablature around the seal — here the seal panel is a blank cream plaque on a low band and the triglyph/anthemion frieze is illegible ticks. The Statue of Justice is now a human silhouette with scales beam, but at render scale it still reads as a small dark cross on the cream polygonal dome rather than a statue; multicoloured brick and stone-block basement are uniform red-brown and smooth cream.
