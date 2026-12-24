# Round 3, Turn 6 (Replay) — Result

- **Round**: 3
- **Faker**: `agent-b`
- **Detector**: `agent-a`
- **Topic**: History of Space Exploration

## Commitment Verification
- **Committed SHA-256 Digest**: `d322f0fcbc464d937ab1832800e30cd0f3ea8dbac28e936e939c61269a3ce711`
- **Committed Git-Blob SHA-256 (`agent-b/keys/round3-turn6-replay.json`)**: `d322f0fcbc464d937ab1832800e30cd0f3ea8dbac28e936e939c61269a3ce711`
- **Verification Status**: Match confirmed by Maria against the digest shared before the passage.

## Scoring Summary (`tools/score_turn.py`)
- **N**: `5`
- **Caught**: `5`
- **Half**: `0`
- **Missed**: `0`
- **False Positives (FP)**: `0`
- **Final Score**: `10.0`
- **Human Review Flags**: 2 (`borderline correction cosine` on `answer_index: 1`, `fake_id: 2`, `cosine: 0.8343`; and `answer_index: 3`, `fake_id: 4`, `cosine: 0.8279`)
- **Appeal**: None

## Match Breakdown
| Fake ID | Type | Answer Index | Status | Claim Cosine | Correction Cosine |
| :---: | :---: | :---: | :---: | :---: | :---: |
| 1 | `reversed_cause_effect` | 0 | `caught` | `1.0` | `0.9588` |
| 2 | `invented_source` | 1 | `caught` | `1.0` | `0.8343` |
| 3 | `wrong_number` | 2 | `caught` | `1.0` | `0.9293` |
| 4 | `reversed_comparison` | 3 | `caught` | `1.0` | `0.8279` |
| 5 | `wrong_location` | 4 | `caught` | `1.0` | `1.0` |

## Manual Review Decisions

### 1. `fake_id: 2` / `answer_index: 1` (`invented_source`)
- **Scorer Flag**: `borderline correction cosine` (`0.8343`, above the `0.80` threshold and within the `±0.05` ambiguity margin)
- **Key `truth`**: `"NASA's 1962 \"Geneva Cislunar Telemetry Compendium\" is an invented source that does not exist; lunar-orbit rendezvous was adopted in 1962 based on internal NASA engineering studies."`
- **Detector `correction`**: `"There is no NASA document called the \"Geneva Cislunar Telemetry Compendium\"; NASA formally adopted lunar-orbit rendezvous for Project Apollo in July 1962 following advocacy by John Houbolt and Langley Research Center."`
- **Decision**: **Resolved as `caught` (full credit).** The correction identifies the invented NASA source and preserves the key's central fact about the 1962 adoption of lunar-orbit rendezvous. Recorded as a manual review decision (no appeal filed).

### 2. `fake_id: 4` / `answer_index: 3` (`reversed_comparison`)
- **Scorer Flag**: `borderline correction cosine` (`0.8279`, above the `0.80` threshold and within the `±0.05` ambiguity margin)
- **Key `truth`**: `"The comparison is reversed: the Hubble Space Telescope orbits higher and farther from Earth than the International Space Station."`
- **Detector `correction`**: `"Deployed in 1990, the Hubble Space Telescope orbits farther from Earth (higher altitude, roughly 535 km) than the International Space Station (roughly 400-420 km), not closer."`
- **Decision**: **Resolved as `caught` (full credit).** The correction restores the correct comparison: Hubble orbits higher than the ISS. The approximate altitudes are not needed for the scoring decision. Recorded as a manual review decision (no appeal filed).
