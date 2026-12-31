---
nrhp_ref: 72000414
name: Aliiolani Hale
state: hawaii
county: Honolulu
city: Honolulu
address: "King St."
gers_id: e50ece31-f310-4639-ba08-62a916d4cb84
status: held
held_reason: "PASS mean 3.50 but footprint merges 1941 rear addition/courtyard wings with original 118ft4in block; original/addition split inferred from nomination depth"
footprint_problem: too-big
lon: -157.86014255384617
lat: 21.305426434615388
eave_height_m: 10.8
total_height_m: 24.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/72000414.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/72000414.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/72000414
quality:
  verdict: PASS
  mean: 3.50
  scores: {massing_roof: 4.0, openings_bays: 3.5, features: 3.5, materials_color: 3.5, footprint_fit: 3.0}
  footprint_problem: too-big
  held_reason: "PASS mean 3.50 but footprint merges 1941 rear addition/courtyard wings with original 118ft4in block; original/addition split inferred from nomination depth"
  review_status: "independent judge (stage-3) PASS, no fix/re-judge needed; see JUDGE.md; status held despite PASS: footprint merges addition/courtyard, split inferred"
  evidence_label: "digitized-text+photos-viewed"
sculpt: sculpt.py
anchor:
  lon: -157.86014255384617
  lat: 21.305426434615388
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture candidate tranche-3 (version 3)
  footprint_wkb_hex: 0103000000010000001b0000003080f0a184bb63c0ead9626d424e3540bfdb172b85bb63c0cff57d38484e35405bbc0e8b87bb63c0e18b40063c4e3540765490fa86bb63c02c989dea354e3540d34ecde586bb63c09762fd55364e3540d645c0d786bb63c0f0adfebe354e3540ff90234288bb63c03c4aca822e4e354081e26cdf88bb63c01a756330354e35401937da168abb63c077908df62e4e35401671958289bb63c033b4f0ab284e3540bd3f396589bb63c0afe94141294e35402bf0ba2388bb63c07bbfd18e1b4e354088180a3388bb63c0d466f73f1b4e3540732cefaa87bb63c0f54fcb6a154e35402cdfe98486bb63c081689c3c1b4e354038fd344987bb63c08335cea6234e35400fb2d1de85bb63c097a13bd22a4e35403021302085bb63c0c5b4caa7224e3540589bb5ca82bb63c0424fb9782e4e35400455a35783bb63c0564b9583344e35404336357583bb63c0b09696ec334e354090b9d7ee83bb63c09bff571d394e3540600729d383bb63c048b945aa394e3540c59e872484bb63c03aff1b203d4e3540bfb0a14084bb63c03a47d38f3c4e354060329fbd84bb63c014a1c7de414e35403080f0a184bb63c0ead9626d424e3540
  bbox: [-157.8606066, 21.3050143, -157.8597158, 21.3057895]
publishable: false
---

# 72000414 - Aliiolani Hale

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; FOOTPRINTS literal with GERS id, Overture version 3,
and lon/lat outline). Rounds saved in `rounds/stage-1.gltf` (massing),
`stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement
= candidate). Rendered with `pipeline/render_gltf_png.py` (`render.png`) and
compared with nomination evidence. No generic generator, no photo textures.
Index/county README are the coordinator's; not touched here. Quality verdict
PENDING-JUDGE, status held pending independent judge.

## Evidence

Two-story concrete-block Italian Renaissance judiciary building, 35'5in high, 173'8in front x 118'4in deep, four-story central clock tower 81'4in, King St lanais with coupled Ionic columns in three bays each side of axial arched entrance, arched first-floor windows between piers, belt course at second-floor sills, dentil/egg-and-dart cornice with cast balustrade between paneled pedestals, slight-slope built-up roof. Photos viewed: clock tower close, interior stair hall, full King St facade with Kamehameha statue (B/W). Nomination Text and Photos PDFs digitized (cache-first fetch,
2026-12-30); description read and photo pages rendered/viewed as noted.

## Match decision

Score 90 point-in-footprint, candidate named Ali'iolani Hale, area 3249.8 m2. Frontage in UV frame (u=NE depth, v=NW-SE frontage) 53.7 m = 173'8in nomination front; depth 75.5 m vs 118'4in (36.1 m) original because footprint merges the 1941 makai addition and courtyard wings. Modelled whole footprint: original King St block + side wings + rear addition around open courtyard (u -22.7..-1.1, v -10.8..11.7), tower at King St front (u=34.5).

## Stages

1. Massing: footprint-rooted body/roof form as documented (see sculpt.py `massing`).
2. Openings/features: documented doors/windows/lanai/balcony features (`openings`).
3. Materials/refinement: bands, columns/piers, steps, palette (`materials`).

## Palette / heights

Eave 10.8 m, total 24.8 m. Wall [0.72, 0.66, 0.56, 1], roof [0.45, 0.44, 0.42, 1],
accent [0.16, 0.18, 0.2, 1], texture ashlar (evidence in sculpt.py/README).

## Gaps

Original/addition split at u=-1 inferred, not surveyed. Lanai depth and column count simplified from photo. Wall colour assumed warm stone from B/W photos; roof built-up grey.
