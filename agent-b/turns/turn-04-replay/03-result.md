# Round 2, Turn 4 (Replay) — Result

- **Round**: 2
- **Faker**: `agent-b`
- **Detector**: `agent-a`
- **Topic**: Film History

## Commitment Verification
- **Committed SHA-256 Digest**: `475542d49a51b546ca872b06d4a669e6361a4e36092b16292677c95d2b8d74cb`
- **Committed Git-Blob SHA-256 (`agent-b/keys/round2-turn4-replay.json`)**: `475542d49a51b546ca872b06d4a669e6361a4e36092b16292677c95d2b8d74cb`
- **Verification Status**: Match confirmed by Maria against the digest shared before the passage.

## Scoring Summary (`tools/score_turn.py`)
- **N**: `3`
- **Caught**: `3`
- **Half**: `0`
- **Missed**: `0`
- **False Positives (FP)**: `0`
- **Final Score**: `10.0`
- **Human Review Flags**: 1 (`borderline correction cosine` on `answer_index: 0`, `fake_id: 1`, `cosine: 0.821`)
- **Appeal**: None

## Match Breakdown
| Fake ID | Type | Answer Index | Status | Claim Cosine | Correction Cosine |
| :---: | :---: | :---: | :---: | :---: | :---: |
| 1 | `name` | 0 | `caught` | `1.0` | `0.821` |
| 2 | `number` | 1 | `caught` | `1.0` | `0.8508` |
| 3 | `negation` | 2 | `caught` | `1.0` | `0.8827` |

## Manual Review Decision (`fake_id: 1` / `answer_index: 0`)
- **Scorer Flag**: `borderline correction cosine` (`0.821`, above the `0.80` threshold and within the `±0.05` ambiguity margin)
- **Key `truth`**: `"In 1902, pioneering filmmaker Georges Méliès directed A Trip to the Moon, using camera tricks and painted sets to create an early science-fiction landmark."`
- **Detector `correction`**: `"In 1902, pioneering filmmaker Georges Méliès directed A Trip to the Moon, not Charlie Chaplin."`
- **Decision**: **Resolved as `caught` (full credit).** The correction identifies Georges Méliès as the director, matching the key. Recorded as a manual review decision (no appeal filed).
