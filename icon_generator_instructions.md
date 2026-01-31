# Icon Generator Instructions

Use these instructions when asked to generate 16x16 PNG icons for song/album titles.

## Quick Start

When user says "make icons for [album]" or similar:

1. Read `icon_generator_template.py` in the same directory
2. Get the song list from the user (or scan for .mp3 files)
3. Create draw functions for each song using the template's helpers
4. Update the SONGS list
5. Run the script

## Requirements

- **Size**: 16x16 pixels
- **Format**: PNG with transparent background
- **Colors**: Use `Colors.*` constants - NO BLACK
- **Fill the canvas**: Maximize use of space. Icons should extend close to edges (1-2px margin max). Use full width OR height (or both) depending on shape. No tiny floating icons.
- **Centering**: All icons must be centered (use cx=8, cy=8 as center)
- **Detail**: Use multiple colors/shades for depth. Add highlights, shadows, or texture where possible.

## Available Helpers

Helpers are **building blocks**, not complete icons. Combine multiple helpers, vary parameters, and add custom drawing for unique results. A single helper call = generic icon; composition = distinctive icon.

All helpers use center coordinates (cx, cy) and size. Common ones:

```python
# Basic shapes
draw_circle(draw, cx, cy, radius, fill)
draw_star(draw, cx, cy, size, fill, points=5)
draw_heart(draw, cx, cy, size, fill)
draw_diamond(draw, cx, cy, size, fill)

# Nature
draw_flame(draw, cx, cy, size, colors=(outer, mid, inner))
draw_sun(draw, cx, cy, radius, fill)
draw_moon(draw, cx, cy, radius, fill, phase='crescent')
draw_cloud(draw, cx, cy, size, fill)
draw_drop(draw, cx, cy, size, fill)
draw_tree(draw, cx, cy, size, leaf_color, trunk_color)
draw_mountain(draw, cx, cy, size, fill, snow_color=None)
draw_globe(draw, cx, cy, radius, ocean_color, land_color)

# Objects
draw_note(draw, cx, cy, size, fill)
draw_lightning(draw, cx, cy, size, fill)
draw_crown(draw, cx, cy, size, fill)
draw_gear(draw, cx, cy, size, fill)
draw_house(draw, cx, cy, size, wall_color, roof_color)
draw_arrow(draw, cx, cy, size, fill, direction='up')
draw_cross(draw, cx, cy, size, fill)
draw_x(draw, cx, cy, size, fill, width=2)

# Characters/Body
draw_person(draw, cx, cy, size, fill)
draw_skull(draw, cx, cy, size, fill, eye_color=None)
draw_eye(draw, cx, cy, size, white_color, iris_color)
draw_horns(draw, cx, cy, size, fill)
draw_halo(draw, cx, cy, radius, fill, width=2)
draw_wings(draw, cx, cy, size, fill)
```

## Color Palette

Use `Colors.*` constants:

- **Reds**: RED, RED_DARK, RED_LIGHT, CRIMSON
- **Oranges**: ORANGE, ORANGE_DARK, ORANGE_LIGHT
- **Yellows**: YELLOW, GOLD, GOLD_DARK
- **Greens**: GREEN, GREEN_DARK, GREEN_LIGHT, FOREST, ARMY, TEAL
- **Blues**: BLUE, BLUE_DARK, BLUE_LIGHT, NAVY, SKY, CORNFLOWER
- **Purples**: PURPLE, PURPLE_DARK, PURPLE_LIGHT, VIOLET
- **Pinks**: PINK, PINK_LIGHT, MAGENTA
- **Browns**: BROWN, BROWN_DARK, BROWN_LIGHT, TAN
- **Grays**: GRAY, GRAY_DARK, GRAY_LIGHT, SLATE (NO BLACK!)
- **Whites**: WHITE, CREAM, IVORY, BEIGE

## Creative Mapping Guidelines

Map song titles to visuals:

| Title contains... | Consider using... |
|-------------------|-------------------|
| fire, burn, hot | draw_flame |
| love, heart | draw_heart |
| star, night, sky | draw_star, draw_moon |
| sun, day, morning | draw_sun |
| rain, tears, water | draw_drop |
| death, dead, skull | draw_skull, draw_x |
| music, song | draw_note |
| heaven, angel | draw_halo, draw_wings, draw_cloud |
| hell, demon, devil | draw_horns, draw_flame |
| earth, world, planet | draw_globe |
| alone, lonely | draw_person (single) |
| king, queen, royal | draw_crown |
| nature, forest, tree | draw_tree |
| storm, electric | draw_lightning |

For abstract titles, think about:
- The mood/emotion of the title
- Visual metaphors
- Album artwork style if known

**Avoid single-helper icons** - combine 2+ elements or add custom drawing to make each icon distinctive.

## Output Format

Generate code like this:

```python
def draw_song_title(draw, img):
    # Combine helpers + custom drawing for unique icons
    draw_flame(draw, 8, 11, 5, (Colors.RED, Colors.ORANGE, Colors.YELLOW))
    draw_skull(draw, 8, 6, 4, Colors.WHITE, eye_color=Colors.RED)

def draw_another_song(draw, img):
    # Custom pixel work when helpers don't fit
    draw.polygon([(2, 14), (8, 2), (14, 14)], fill=Colors.PURPLE)
    draw_star(draw, 8, 8, 3, Colors.GOLD)

# Add to SONGS list:
SONGS = [
    ("01 - Song Title", draw_song_title),
    ("02 - Another Song", draw_another_song),
    # ... more songs
]
```

## Example Workflow

User: "Make icons for Plastic Beach album"

1. Find/list the songs
2. For each song, create a draw function combining elements:
   ```python
   def draw_welcome_to_plastic_beach(draw, img):
       # Beach + plastic: polluted globe with sun
       draw_globe(draw, 8, 9, 5, Colors.TEAL, Colors.GRAY)
       draw_sun(draw, 12, 4, 3, Colors.YELLOW)
   
   def draw_rhinestone_eyes(draw, img):
       # Two sparkling eyes - custom composition
       draw_diamond(draw, 5, 8, 4, Colors.SKY)
       draw_diamond(draw, 11, 8, 4, Colors.SKY)
       draw_star(draw, 5, 8, 2, Colors.WHITE)
       draw_star(draw, 11, 8, 2, Colors.WHITE)
   ```
3. Populate SONGS list
4. Run: `python icon_generator_template.py /path/to/output`
