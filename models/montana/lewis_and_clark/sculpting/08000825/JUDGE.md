# Judge — 08000825 Broadwater, Charles A., House

- Sculptor agent: `daca2d77-0bf2-45e0-8194-379bd69eef83` (did not judge)
- Judge agent: `e434ac8d-275a-42c6-b403-dc3c6b850020 (independent blind judge; did not sculpt)`
- Method: independent blind critical judge. Initial scores from index evidence/materials + `iteration-3.png` + candidate bounds/footprint, recorded BEFORE reading sculptor README/improvement claims (README not read). Pass bar: footprintFit >= 3, no category < 3, mean >= 3.5.
- Evidence/bounds: Text-only (index photoSynthesis: render is NPS placeholder): 2.5-story Shingle Style, wood shingle cladding/roofing, steeply pitched gable, asymmetrical facade, turret, extensive recessed rear porch (enclosed). Footprint 7.0x14.5 m; candidate 12.8x15.6x11.1 m (turret/bay/vestibule/porch well beyond narrow footprint).
- Materials: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08000825.pdf ; https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08000825.pdf
- Scores (massing / openings / features / materials / footprintFit, /5):
  - Initial (iteration-3): 3.5 / 3.0 / 3.5 / 2.5 / 2.5 (mean 3.00)
  - Final (iteration-4-judge): 3.5 / 3.0 / 3.5 / 3.5 / 2.5 (mean 3.20)
- Largest discrepancy: Shingle/siding rendered pale beige, sandstone trim indistinguishable; candidate nearly twice footprint width; turret finial oversize spike.
- Fix applied: Stage 4: darker shingle wall baseColorFactor + light pattern; accent shingle-course bands + flared belt course east, circle-window trim rings, turret finial collar. Footprint overshoot not fixable in stage 4. Implemented as `judge_stage4(s)` in `sculpt.py` (stage 4; stages 1-3 unchanged), rebuilt `candidate.gltf` with `--stage 4`, rendered `iteration-4-judge.png`. `models-by-gers/` and county `index.yaml` not overwritten.
- Common material note: iteration-3 wall material carried a coloured pattern texture but no `baseColorFactor`, so the preview renderer defaulted every wall to beige. Stage 4 sets `baseColorFactor` to the wall colour with a light pattern texture, so colour reads in preview and multiplies correctly in texture viewers.
- Verdict: **held — footprintFit 2.5 < 3, mean 3.20 < 3.5, text-only; footprint too narrow for sculpted turret/bay/porch, needs rematch/GIS review**
