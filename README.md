# Moradune Character Design and Forensic Image Reference Studies

# Moradune Forensic Image Study

**Public discovery:** [Research directory](https://dastardlyrat.github.io/research.html) · [Machine index](https://dastardlyrat.github.io/machine.html) · [Component map](https://dastardlyrat.github.io/repositories/moradune-forensic-image-study/index.json). Reference-only navigation; no execution or production authority.

A study of four Moradune drawings, with 24 lossless crops covering the face, body, hands, feet, and tail.

![Full-body Moradune ink illustration showing pointed ears, clawed hands and feet, and a banded tail](images/moradune-reference.png)

*Full-body illustration credited to **Maufus**. This synthesis draws on the studies. The illustration shows one possible design and serves as a visual reference alongside the four source records.*

## Start here

1. Choose **Code → Download ZIP** on GitHub.
2. Upload the ZIP to an LLM chat that can open archives.
3. Paste this prompt:

> Open the attached Moradune archive. Read the cross-study JSON, then inspect the source crops and full-body illustration if you can view them. Tell me which features recur across the drawings, which vary by pose or costume, and what remains uncertain. Cite the source record for each observation. Tell me if you cannot open the ZIP or inspect an image.

If your chat cannot open ZIPs, extract it and attach [the cross-study JSON](moradune_cross_study.json), the crops you want to discuss, and the full-body illustration.

### Other things to ask the LLM

- **Compare two poses.** “Compare the two dance studies. Describe the weight shifts, the supporting feet, and changes in the visible tail. Separate direct observations from inferences.”
- **Plan a new drawing.** “Ask me which pose and expression I want. Use the source studies and the full-body illustration to make a drawing brief. Leave color, scale, and hidden anatomy open unless I choose them.”
- **Recover a source drawing.** “Ask me which of the four drawings I want. If you can run the included decoder, restore the JPEG and give it to me as a download. Otherwise, show me the local command.”

## Browse the studies

| Drawing | Source record | Crops |
| --- | --- | --- |
| Dancing | [JSON](forensic/dancing.json) | [Face, body, and extremities](crops/dancing/) |
| Dancing Two | [JSON](forensic/dancing_two.json) | [Face, body, and extremities](crops/dancing_two/) |
| Devious | [JSON](forensic/devious.json) | [Head, body, and limb fragments](crops/devious/) |
| Hat study | [JSON](forensic/hat_study.json) | [Face, hat, body, and hands](crops/hat_study/) |

Crop coordinates identify inspection windows, which can overlap adjacent forms. The sources leave physical scale, depth, and coloration unresolved.

## Restore images locally

From the extracted folder, run these commands with Python 3:

```sh
python3 restore.py forensic/dancing.json jpeg restored.jpg
python3 restore.py forensic/dancing.json rgb restored.rgb
```

The first command restores the metadata-stripped JPEG. The second writes the decoded RGB pixels. Each record documents raster dimensions and row stride, and the decoder checks SHA-256 before writing. The embedded JPEGs omit metadata, and the decoded pixels were verified against the uploads.
