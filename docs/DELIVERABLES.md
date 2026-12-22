# Defense deliverables

The source generator is `scripts/create_defense_materials.py`. It creates the editable presentation and speech document in this folder. GitHub Actions then exports PDFs with LibreOffice and commits all four deliverables.

## Files

- `BLM602_P13_Savunma_Sunumu.pptx` — editable 19-slide presentation.
- `BLM602_P13_Savunma_Sunumu.pdf` — exported presentation PDF.
- `BLM602_P13_Konusma_Metni.docx` — editable slide-by-slide speech script.
- `BLM602_P13_Konusma_Metni.pdf` — exported speech PDF.

## Regenerate locally

Install the Python dependencies:

```bash
python -m pip install python-pptx python-docx
```

Then run:

```bash
P13_OUTPUT_DIR=docs/deliverables python scripts/create_defense_materials.py
libreoffice --headless --convert-to pdf --outdir docs/deliverables docs/deliverables/BLM602_P13_Savunma_Sunumu.pptx
libreoffice --headless --convert-to pdf --outdir docs/deliverables docs/deliverables/BLM602_P13_Konusma_Metni.docx
```

The presentation and speech script explicitly distinguish implemented code from assumptions and unverified deployment claims. In particular, RF probabilities require calibration, the λ₂ consensus implementation is currently a single-process message-passing simulator, the C++ engine has less coverage than Python, and GPU execution needs target-hardware measurement.
