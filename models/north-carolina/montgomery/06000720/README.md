---
nrhp_ref: '06000720'
name: Hotel Troy
state: north-carolina
county: montgomery
city: Troy
address: NW corner of N. Main and Smitherman Sts.
gers_id: 2221dd40-07aa-4ad4-a602-50e83d68539a
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues; identity_held assumptive <=25m corner match score 28.5<34
lon: -79.89507606
lat: 35.362437240000006
eave_height_m: 11.2
total_height_m: 11.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/06000720.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/06000720.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/06000720
sculpt: sculpt.py
anchor:
  lon: -79.89507606
  lat: 35.362437240000006
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000006000000ff93bf7b47f953c0735cd77965ae4140f3b7f3b347f953c07841e9b067ae4140d3d457fc4bf953c078d1579066ae41402704615d4bf953c0dbf1704c60ae41407d45121846f953c05d401eb061ae4140ff93bf7b47f953c0735cd77965ae4140
  bbox:
  - -79.8952628
  - 35.3623138
  - -79.8949032
  - 35.3625394
publishable: false
footprint_problem: wrong-shape
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues; identity_held assumptive <=25m corner match score 28.5<34
  sculptor_agent: acf7dc7d-ab04-419a-8bf0-6a58a346a142 ncC
  judge_agent: 9a8ff4e0-6d29-4971-95e7-76c0ebfe3479 J2 independent (did not sculpt)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 06000720 — Hotel Troy

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

NPS cache-shared Text/Photos are identical 22151-byte not-digitized placeholders; substitute NC HPO nomination MG0054 Section 7 read via web extract, no photos viewed. 1908-09 three-story seven-bay (N.Main, east) by eight-bay (Smitherman, south) pressed-brick Classical Revival block over full basement on sloping site; east facade angled to Main St curve; three Mesker cast-iron storefronts, arched lobby entrance centre front with cream brick voussoirs, single/paired 1/1 sash stone sills/lintels upper, bricked windows west(6)/north(4), molded metal dentil cornice parapet with urns, composition roof, south basement storefront/steps, former south balconies removed.

## Match decision

Chosen GERS `2221dd40-07aa-4ad4-a602-50e83d68539a` v2, score 28.5, dist 11.5 m,
area 555.3 m², sources OpenStreetMap, Microsoft ML Buildings. score 28.5 (<34) but nearest 11.5m <=25m at named NW corner Main/Smitherman, margin 22.1 over next (6.4/33.6m/972m2 rejected too large/north), area 555.3m2 fits 7x8-bay block; identity_held assumptive road/corner match, no name/address in footprint.
Anchor = footprint ring vertex-mean (-79.89507606, 35.362437240000006), never the NRHP point
(-79.89532743299998, 35.36259366300004).

## Model / stages / palette / heights

1. Massing: footprint-rooted 29.6×21.4 m block on footprint axes (u at 9.1°), roof massing per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence above.
3. Refinement: cornice/bands, chimneys/porch/portico/steps as documented or flagged inference; ornament simplified.

Eave/parapet 11.2m total 11.7m inferred 3 stories over basement; Overture height 8.33m understates documented massing, not used. Gaps/inference flagged in held_reason and above; unseen elevations
follow the documented rhythm. Mapillary not used.

## Judge reviews

# Judge review - 06000720 Hotel Troy

Scores: 3/3/2/3/2 = 2.6
Verdict: HELD
Largest discrepancy: rectangular 29.6x21.4m block does not follow the angled/pentagonal footprint (555m2) or angled east facade, and bricked west/north windows are modelled as glazed sash
footprintProblem: wrong-shape

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar: mean>=3.5, no category <3, footprint>=3.

## Critique
Massing: 3-storey block and parapet height plausible, but shallow hip roof reads as a hipped cap rather than composition roof behind a dentil cornice parapet; no urns. Openings: east 7 and south 8 upper bays correct in count and regular, but centre arched lobby door overlaps the centre Mesker storefront at the same bay, south ground row conflates basement/storefront level, and documented bricked windows west(6)/north(4) are open glazed windows. Features: storefronts/arch/cornice band present only as flat windows/bands; Mesker cast-iron, cream voussoirs, dentils and urns absent. Materials: pressed-brick red-brown plausible, stone trim not differentiated. Footprint/identity: assumptive 11.5m corner match (score 28.5) is plausible by corner/size/margin, but model rectangle (633m2 plan) overruns the 555m2 angled footprint, so fit is poor.

## Regression / detail check
Stage-3 candidate judged as-is (rounds stage-1/2/3 present; no prior judge round, so no inter-round regression to score). Window/opening regularity checked in sculpt.py and render: bays are evenly spaced with no irregular overlapping shapes except where noted above. Silhouette details checked against text: chimneys, dormers, porch/portico, steeple/spire/cross, signage (none documented/modelled) and ornament as noted above; no statue-vs-spire confusion. Rendered candidate.gltf with pipeline/render_gltf_png.py and viewed it; diagonal wall triangulation/bowtie window shading in that renderer was not counted against the model where sculpt.py shows regular openings.

## Evidence quality
HPO Section 7 text only via README/sculpt docstring; NPS PDFs not-digitized placeholders, no photos viewed - text-only judging. NPS nomination PDFs were not-digitized placeholders per README; substitute HPO/summary text in README + sculpt.py docstring was the evidence base. No Mapillary used.

## Independence
Independent judge J2: did not sculpt this building, did not edit sculpt.py or README.md. Local only, no GitHub.
