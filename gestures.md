# Simple One-Hand Gesture Classifier

This project uses a small feed-forward neural network to classify a few simplified one-hand gestures.

The input comes from **five flex sensors**, one for each finger:

```text
[thumb, index, middle, ring, pinky]
```

Each sensor gives a value representing how much that finger is bent. The system does **not** use hand movement, hand orientation, hand position, or two-hand gestures. Because of this, the project should be understood as a simple gesture classifier, not a full sign language recognition system.

## Input

Each sample contains five numeric values:

```text
thumb, index, middle, ring, pinky
```

The values should represent finger bend. A useful way to think about the values is:

```text
0 = finger mostly straight
1 = finger mostly bent
```

In practice, the raw sensor values can be normalized into this range.

## Gesture Set

We chose five gesture labels:

1. `HELLO`
2. `GOOD`
3. `I_LOVE_YOU`
4. `CALL_ME`
5. `BYE`

Some of these are simplified versions inspired by common signs or gestures. Since the system only measures finger bend, gestures that normally depend on motion or orientation are represented using static hand shapes.

## Gesture Definitions

| Label | Description | Approximate Bend Vector |
|---|---|---|
| `HELLO` | Thumb bent inward, all other fingers straight | `[1, 0, 0, 0, 0]` |
| `GOOD` | Simplified OK-like shape: thumb and index bent, other fingers straight | `[1, 1, 0, 0, 0]` |
| `I_LOVE_YOU` | Thumb, index, and pinky straight; middle and ring bent | `[0, 0, 1, 1, 0]` |
| `CALL_ME` | Thumb and pinky straight; index, middle, and ring bent | `[0, 1, 1, 1, 0]` |
| `BYE` | Full fist: all fingers bent | `[1, 1, 1, 1, 1]` |

## Notes

The gestures were selected because they have clearly different finger-bend patterns. This makes them suitable for a simple neural network using only five input values.

The main limitation is that the system cannot distinguish gestures that require movement, palm direction, hand location, or contact between fingers. For example, the real meanings of `HELLO` and `BYE` usually involve motion, but in this project they are represented as fixed hand shapes.

## Suggested Model Shape

A simple feed-forward neural network can be used with:

```text
5 input values -> hidden layer -> 5 output classes
```

The five output classes correspond to:

```text
HELLO, GOOD, I_LOVE_YOU, CALL_ME, BYE
```
