# HandBinds

## Features

- Detects up to two gestures from either one of or both your hands in real time using Mediapipe and a trained PyTorch MLP model. ([Andrew's Hand Gesture Classifier]<https://github.com/martinezjandrew/hand-gesture-classifier>)
- Supports combined gestures (e.g. `fist+peace`) as unique keybinds.
- Configurable keybinds via TOML in accordance to the `Keyboard` Python package.
- Trigger-once logic with inactivity timeout to avoid repeated inputs.

## Configuration

Example of a `config.toml` file:

```Python
[single]
fist = "right"
peace = "space"

[combinded]
fist+peace = "ctrl+right"
```

### Available Tables

- `single` - Defines what happens when the service detects a single gesture.
- `combined` - Defines what happens when the service detects two gestures.

### Available Gestures

- `call`
- `dislike`
- `fist`
- `four`
- `grabbing`
- `grip`
- `hand_heart2`
- `hand_heart`
- `holy`
- `like`
- `little_finger`
- `middle_finger`
- `no_gesture`
- `mute`
- `ok`
- `one`
- `peace`
- `peace_inverted`
- `point`
- `palm`
- `rock`
- `stop`
- `stop_inverted`
- `take_picture`
- `three`
- `three2`
- `three3`
- `three_gun`
- `thumb_index2`
- `thumb_index`
- `timeout`
- `two_up_inverted`
- `two_up`
- `xsign`

### Available Actions

When assigning gestures to keybinds in your `config.toml`, you can use:

1. Any alphanumeric keys.
2. Special keys.

   | Key Name | Description       |
   | -------- | ----------------- |
   | `ctrl`   | Control key       |
   | `shift`  | Shift key         |
   | `alt`    | Alt key           |
   | `cmd`    | Command key (Mac) |
   | `enter`  | Enter / Return    |
   | `space`  | Spacebar          |
   | `tab`    | Tab key           |
   | `esc`    | Escape key        |
   | `up`     | Up arrow          |
   | `down`   | Down arrow        |
   | `left`   | Left arrow        |
   | `right`  | Right arrow       |

3. Combination keys
   - You can combine keys using "+".
   - Order does not matter; combined gestures are normalized internally.
