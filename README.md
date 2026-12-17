# Avatar Work Pet: avatar art

The [Avatar Work Pet](https://github.com/zhengtongxin/avatar-work-pet) app downloads its avatars from this repository. Add an avatar here and it shows up in the app's Avatar menu within a few hours, with no app update.

## Action preview

![Full avatar cast in their menu colours](cast-preview.png)

![Snorlax, Cinnamoroll, Kirby and the Little Prince in their menu colours, walking, drinking and taking a toilet break](action-preview.png)

## Layout

```
manifest.json
<id>/<action>/00.png, 01.png, ...
```

Every avatar has the same ten actions with the same number of frames:

| Action | Frames | Shown when |
|---|---|---|
| `idle` | 1 | resting |
| `hello` | 5 | the app opens |
| `sleep` | 5 | a nap, or hungry |
| `stretch` | 4 | idle |
| `jump` | 5 | idle |
| `shake` | 5 | idle |
| `toilet` | 10 | a toilet break is logged |
| `run` | 8 | a walk is logged |
| `drink` | 5 | water is logged, or the pet is fed |
| `offwork` | 8 | work ends, or a game is won |

## Frame rules

- PNG, 256 × 256 pixels, transparent background, under 400 KB each.
- Full body, feet on the same ground line in every frame (about y = 210), centred left to right.
- The same character in every frame: same colours, proportions and line weight.
- `idle/00.png` is also the menu picture, so it must look good on its own.
- Original designs and fan-drawn interpretations are welcome. Draw your own frames rather than copying official sprites, and respect any applicable rights.

## manifest.json

```json
{ "avatars": [ {
    "id": "fox",
    "name": "Fox",
    "name_zh": "狐狸",
    "background": "FFE0B2",
    "version": 1,
    "symbols": ["🍇", "🍂", "🐾", "🌙", "🍄", "🧣"],
    "sudoku": "Foxdoku",
    "sudoku_zh": "狐狸数独"
} ] }
```

- `id`: the folder name. Lowercase letters, digits and hyphens, at most 32 characters.
- `background`: the circle colour behind the pet, six hex digits.
- `version`: raise it by 1 after changing an avatar's frames, so apps download them again.
- `symbols`: six small pictures the games use for this avatar.
- `sudoku`, `sudoku_zh`: what this avatar's sudoku game is called.

## Adding an avatar

1. Draw the 56 frames and put them in `<id>/<action>/`.
2. Add the avatar to `manifest.json`.
3. Commit to `main`.
