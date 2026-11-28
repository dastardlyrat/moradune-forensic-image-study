# Moradune forensic studies

Four reconstructable source records and 24 lossless source-pixel study crops, grouped by face, body, and extremities. Read moradune_cross_study.json for the comparison and the forensic records for source coordinates and local observations.

Restore the metadata-stripped JPEG with `python3 restore.py forensic/dancing.json jpeg restored.jpg` or recover decoded pixels with `python3 restore.py forensic/dancing.json rgb restored.rgb`. Each JSON contains both payloads and SHA-256 checksums. Crop boxes are inspection windows and can overlap adjacent forms.

## Start here

Upload the ZIP to an LLM that can open archives. Ask it to read the cross-study JSON and compare the face, body and extremity crops. Tell it whether you want a summary, a comparison, or a brief for a new drawing. Ask it to identify the source record for each observation.

## Public copy

The embedded JPEGs omit metadata. Decoded pixels were verified unchanged. File and record names describe the studies.
