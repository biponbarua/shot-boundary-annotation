# Shot Boundary Annotation

A small project showing how I annotate shot boundaries (cuts and transitions) in video, plus a Python tool that checks annotation files for mistakes.

Everything here is my own work. The guideline is written from general film-editing terms, and the example file uses a made-up sample clip to demonstrate the format. No client videos, data or guidelines are included.

## What's inside

| File | Description |
|------|-------------|
| [GUIDELINE.md](GUIDELINE.md) | Transition types, what is *not* a boundary, and annotation rules |
| [example_annotations.csv](example_annotations.csv) | Example annotation file showing the format |
| [validate_annotations.py](validate_annotations.py) | Checks an annotation CSV for format, ordering and logic errors |

## Annotation format

| Column | Example | Meaning |
|--------|---------|---------|
| `video_id` | `sample_clip_01` | Which video the row belongs to |
| `boundary_id` | `3` | Running number of the boundary |
| `type` | `dissolve` | `cut`, `fade_in`, `fade_out`, `dissolve`, `wipe` or `other` |
| `start_time` | `17.200` | Start of the transition in seconds |
| `end_time` | `18.400` | End of the transition (same as start for a cut) |
| `notes` | `left-to-right wipe` | Anything a reviewer should know |

## Running the validator

Requires Python 3 only (no extra packages).

```bash
python validate_annotations.py example_annotations.csv
```

Output:

```
Boundaries checked: 7
  cut: 3
  dissolve: 1
  fade_in: 1
  fade_out: 1
  wipe: 1

All checks passed.
```

It catches common annotation mistakes, for example:

```
WARNING  Line 3: within 0.5s of the previous boundary, double-check it
ERROR    Line 3: a cut must have start_time equal to end_time
ERROR    Line 4: a dissolve must have end_time after start_time
ERROR    Line 5: unknown type 'zoom'
```

## Why this matters

In annotation work, small format errors (a dissolve with no duration, rows out of order) can break a whole dataset. Checking files automatically before submission keeps quality high and saves reviewers' time.
