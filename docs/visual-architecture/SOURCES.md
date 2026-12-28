# Leaf HSV Lab · implementation map

Rules run in order. The first match wins. The whole photo contributes to the result, including its background.

Based on `c425b97473ba5af55ca1309dac8f3a1e2a40bdeb`. These diagrams summarize selected source paths. They do not certify a deployed environment.

| Diagram | PNG | Editable SVG |
| --- | --- | --- |
| Workflow Light | [Open](workflow-light.png) | [Edit](workflow-light.svg) |
| Workflow Dark | [Open](workflow-dark.png) | [Edit](workflow-dark.svg) |
| Linkedin | [Open](linkedin.png) | [Edit](linkedin.svg) |

[Shared diagram data](diagram.json) defines the labels, order, branches and source keys for both themes. The SVGs retain text. The PNGs preserve the intended typography.

## Reading the arrows

The rows below pair each transition with its implementation references. Numbers refer to the source table. Dashed connectors show conditional paths or related outcomes.

| View | From | To | Condition or operation | Sources |
| --- | --- | --- | --- | --- |
| Workflow | Pick a photo | Convert to HSV | Average each channel | 1, 2 |
| Workflow | Convert to HSV | Check ranges | First matching rule | 2, 3 |
| Workflow | Check ranges | Show result | Print and display | 3, 4 |
| Branch | Pick a photo | Print error | Read fails · Exit the script | 1 |
| Branch | Check ranges | Unknown | No rule fits · Use fallback label | 3 |
| Branch | Show result | Close window | Key pressed · End display | 4 |
| Overview | Open a leaf photo | Average three channels | Measure hue, saturation and brightness. | 1, 2, 3, 4 |
| Overview | Average three channels | Test ordered ranges | Return a label or mark it unknown. | 1, 2, 3, 4 |

## Source references

| Key | Responsibility | Files at the reviewed revision |
| --- | --- | --- |
| 1 | Read file | [CV_Project.py L23–31](../../CV_Project.py#L23-L31) |
| 2 | Color conversion | [CV_Project.py L4–9](../../CV_Project.py#L4-L9) · [CV_Project.py L33–34](../../CV_Project.py#L33-L34) |
| 3 | Ordered rules | [CV_Project.py L11–21](../../CV_Project.py#L11-L21) |
| 4 | Output | [CV_Project.py L36–44](../../CV_Project.py#L36-L44) |

## Boundaries

- OPENCV · RULE-BASED DEMO. Rules run in order. The first match wins. The whole photo contributes to the result, including its background.
