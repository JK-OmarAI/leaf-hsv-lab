# Crop monitoring with OpenCV

![Worked example. Hue 95, saturation 60 and value 130 satisfy the first rule, which returns healthy.](docs/overview.png)

[CV_Project.py](CV_Project.py) converts a leaf photograph to HSV and averages each channel across the entire frame. It checks the ranges in order and uses the first match. The red bands in the diagram show the first rule. White dots mark a worked example.

| Rule in evaluation order | Hue | Saturation | Value |
| --- | --- | --- | --- |
| Healthy | 85–110 | 30–90 | 115–150 |
| Wilted | 20–90 | 101–163 | 144.5–171.5 |
| Infected | 30–42 | 110–175 | 120–175 |
| Dead | 42–100 | 60–110 | 98–150 |

If no rule matches, the result is `Unknown`. Some ranges overlap. Background color and lighting affect the averages, so this exercise cannot diagnose plant disease.

<!-- BW-VA1 -->
## Workflow map

Rules run in order. The first match wins. The whole photo contributes to the result, including its background.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/visual-architecture/workflow-dark.png">
  <img src="docs/visual-architecture/workflow-light.png" alt="Leaf HSV Lab · Pick a photo → Convert to HSV → Check ranges → Show result" width="100%">
</picture>

[Light SVG](docs/visual-architecture/workflow-light.svg) · [Dark SVG](docs/visual-architecture/workflow-dark.svg) · [Source references](docs/visual-architecture/SOURCES.md) · [Editable data](docs/visual-architecture/diagram.json)

<!-- /BW-VA1 -->

## Run locally

From the repository root, use an environment with an OpenCV display window available.

```sh
python -m pip install -r requirements.txt
python CV_Project.py
```

Enter a number from 1 to 20 to select a [dataset image](dataset/). Read the channel averages in the terminal, then press a key in the image window to close it.
