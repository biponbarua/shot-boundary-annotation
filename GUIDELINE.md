# Shot Boundary Annotation Guideline

My own guideline for marking where one shot ends and the next begins in a video. Written from general film-editing terms, not from any employer's documentation.

## Key terms

- **Shot:** a continuous stretch of footage from one camera take, with no edit inside it.
- **Shot boundary:** the point (or short span) where one shot changes to another.

## Transition types

| Type | What it looks like | How to mark it |
|------|--------------------|----------------|
| `cut` | Instant change from one frame to the next | `start_time` = `end_time` (a single point) |
| `fade_in` | Picture appears gradually from black or white | Span from first non-black frame to full picture |
| `fade_out` | Picture gradually goes to black or white | Span from first darkening frame to fully black |
| `dissolve` | One shot blends into the next; both visible at once | Span from first blended frame to last blended frame |
| `wipe` | New shot slides or sweeps across the old one | Span covering the whole wipe movement |
| `other` | Any other edit effect (e.g. flash, glitch, zoom transition) | Span covering the effect; describe it in `notes` |

## What is NOT a shot boundary

- **Camera movement** (pan, tilt, zoom) inside one take.
- **Fast motion or flashes** in the scene, such as a camera flash or lightning, with no edit.
- **On-screen text or graphics** appearing over the same shot.
- **Objects passing close to the lens** that briefly block the view.

When unsure, step through frame by frame: if the background, angle and lighting all stay continuous, it is the same shot.

## Annotation rules

1. Times are in seconds with millisecond precision (e.g. `12.480`).
2. Rows are in time order and must not overlap.
3. For a `cut`, `start_time` and `end_time` are equal.
4. For any gradual transition, `end_time` must be greater than `start_time`.
5. Use `notes` for anything a reviewer should know (e.g. "dissolve over dark scene, edges hard to see").

## Quality checks before submitting

- Watch the whole video once at normal speed, then a second time pausing at each boundary.
- Run `validate_annotations.py` to catch format and ordering errors.
- Re-check any boundary marked within 0.5 seconds of another one.
