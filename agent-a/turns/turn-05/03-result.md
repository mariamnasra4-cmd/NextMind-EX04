# Round 3, Turn 5 — Result

- **Round**: 3
- **Faker**: `agent-a`
- **Detector**: `agent-b`
- **Topic**: History of space exploration

## Commitment Verification
- **Committed SHA-256 Digest**: `0ac3cf076031127e4d44946eaafcb296dd0e594d2d78e617c484fa4814eaaed4`
- **Committed Git-Blob SHA-256 (`agent-a/keys/round3-turn5.json`)**: `0ac3cf076031127e4d44946eaafcb296dd0e594d2d78e617c484fa4814eaaed4`
- **Verification Status**: Match confirmed by Basmala against the digest shared before the passage.

## Scoring Summary (`tools/score_turn.py`)
- **N**: `5`
- **Caught**: `5`
- **Half**: `0`
- **Missed**: `0`
- **False Positives (FP)**: `0`
- **Score**: `10.0`
- **Human Review Flags**: 1 (`borderline correction cosine` on `answer_index: 2`, `fake_id: 3`, `cosine: 0.8394`)
- **Appeal**: None

## Match Breakdown
| Fake ID | Type | Answer Index | Status | Claim Cosine | Correction Cosine |
| :---: | :---: | :---: | :---: | :---: | :---: |
| 1 | `subtle` | 0 | `caught` | `0.8991` | `0.9124` |
| 2 | `subtle` | 1 | `caught` | `0.88` | `0.8658` |
| 3 | `subtle` | 2 | `caught` | `0.879` | `0.8394` |
| 4 | `subtle` | 3 | `caught` | `1.0` | `1.0` |
| 5 | `subtle` | 4 | `caught` | `1.0` | `1.0` |

## Review Decision (`answer_index: 2`, `fake_id: 3`)
- **Key `truth`**: "Voyager 1 sent back detailed observations from flybys of Jupiter and Saturn only before entering interstellar space in 2012; Voyager 2 flew past Uranus."
- **Detector `correction`**: "Voyager 1 conducted flybys of Jupiter and Saturn only, not Uranus; Voyager 2 flew by Uranus."
- **Flag**: `borderline correction cosine` (`0.8394`).
- **Decision**: **Full credit confirmed (`caught`).** The detector's correction matches the key in meaning completely: it states that Voyager 1 flew past Jupiter and Saturn only (not Uranus) and accurately attributes the Uranus flyby to Voyager 2. The lower cosine score reflects only the omission of accurate, unchanged surrounding context ("sent back detailed observations from" and "before entering interstellar space in 2012") and minor synonym phrasing ("conducted flybys" / "flew by"). It exceeds the `0.80` qualification threshold in `RULES.md` and is explicitly accepted by the faker.
