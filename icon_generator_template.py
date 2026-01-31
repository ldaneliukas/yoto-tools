#!/usr/bin/env python3
"""
Icon Generator Template
=======================
Reusable template for generating 16x16 PNG icons for song titles.
See icon_generator_instructions.md for how to use this with Claude.

Usage:
    python icon_generator_template.py [output_directory]

If no output directory specified, uses current directory.
"""

import os
import sys
from PIL import Image, ImageDraw


# =============================================================================
# CONFIGURATION - Edit these for each album
# =============================================================================

OUTPUT_DIR = sys.argv[1] if len(sys.argv) > 1 else "."

# Song list - fill in for each album
# Format: ("filename_without_extension", draw_function)
SONGS = [
    # ("01 - Song Title", draw_song_title),
]


# =============================================================================
# COLOR PALETTE - Predefined colors (no black!)
# =============================================================================

class Colors:
    # Reds
    RED = (220, 60, 50, 255)
    RED_DARK = (170, 40, 40, 255)
    RED_LIGHT = (255, 100, 100, 255)
    CRIMSON = (220, 20, 60, 255)

    # Oranges
    ORANGE = (255, 140, 0, 255)
    ORANGE_DARK = (255, 100, 0, 255)
    ORANGE_LIGHT = (255, 180, 50, 255)

    # Yellows
    YELLOW = (255, 220, 50, 255)
    GOLD = (255, 200, 50, 255)
    GOLD_DARK = (200, 150, 30, 255)

    # Greens
    GREEN = (34, 180, 34, 255)
    GREEN_DARK = (20, 120, 20, 255)
    GREEN_LIGHT = (50, 205, 50, 255)
    FOREST = (34, 139, 34, 255)
    ARMY = (85, 120, 60, 255)
    TEAL = (64, 224, 208, 255)

    # Blues
    BLUE = (70, 130, 180, 255)
    BLUE_DARK = (50, 100, 150, 255)
    BLUE_LIGHT = (100, 160, 210, 255)
    NAVY = (30, 60, 120, 255)
    SKY = (135, 206, 235, 255)
    CORNFLOWER = (100, 149, 237, 255)

    # Purples
    PURPLE = (148, 103, 189, 255)
    PURPLE_DARK = (118, 73, 159, 255)
    PURPLE_LIGHT = (180, 140, 210, 255)
    VIOLET = (138, 43, 226, 255)

    # Pinks
    PINK = (255, 105, 180, 255)
    PINK_LIGHT = (255, 182, 193, 255)
    MAGENTA = (255, 0, 255, 255)

    # Browns
    BROWN = (139, 90, 43, 255)
    BROWN_DARK = (101, 67, 33, 255)
    BROWN_LIGHT = (180, 120, 60, 255)
    TAN = (210, 180, 140, 255)

    # Grays (no black!)
    GRAY = (128, 128, 128, 255)
    GRAY_DARK = (70, 70, 80, 255)
    GRAY_LIGHT = (180, 180, 180, 255)
    SLATE = (100, 100, 110, 255)

    # Whites/Creams
    WHITE = (255, 255, 255, 255)
    CREAM = (255, 250, 230, 255)
    IVORY = (255, 255, 240, 255)
    BEIGE = (245, 245, 220, 255)


# =============================================================================
# SHAPE HELPERS - Common reusable shapes
# =============================================================================

def draw_circle(draw, cx, cy, radius, fill):
    """Draw a filled circle centered at (cx, cy)."""
    draw.ellipse([cx - radius, cy - radius, cx + radius, cy + radius], fill=fill)


def draw_ring(draw, cx, cy, radius, color, width=2):
    """Draw a ring/circle outline."""
    draw.ellipse([cx - radius, cy - radius, cx + radius, cy + radius], outline=color, width=width)


def draw_star(draw, cx, cy, size, fill, points=5):
    """Draw a star centered at (cx, cy)."""
    import math
    outer_r = size
    inner_r = size * 0.4
    pts = []
    for i in range(points * 2):
        r = outer_r if i % 2 == 0 else inner_r
        angle = (i * math.pi / points) - math.pi / 2
        pts.append((cx + r * math.cos(angle), cy + r * math.sin(angle)))
    draw.polygon(pts, fill=fill)


def draw_heart(draw, cx, cy, size, fill):
    """Draw a heart shape centered at (cx, cy)."""
    s = size
    # Two circles for top bumps
    draw.ellipse([cx - s, cy - s//2, cx, cy + s//2], fill=fill)
    draw.ellipse([cx, cy - s//2, cx + s, cy + s//2], fill=fill)
    # Triangle for bottom point
    draw.polygon([(cx - s, cy), (cx + s, cy), (cx, cy + s)], fill=fill)


def draw_flame(draw, cx, cy, size, colors=None):
    """Draw a flame. colors = (outer, middle, inner) or uses defaults."""
    if colors is None:
        colors = (Colors.RED, Colors.ORANGE, Colors.YELLOW)
    s = size
    # Outer flame
    draw.polygon([
        (cx, cy - s), (cx - s//2, cy), (cx - s//3, cy + s//2),
        (cx, cy + s), (cx + s//3, cy + s//2), (cx + s//2, cy)
    ], fill=colors[0])
    # Middle
    draw.polygon([
        (cx, cy - s//2), (cx - s//3, cy + s//4), (cx, cy + s//2), (cx + s//3, cy + s//4)
    ], fill=colors[1])
    # Inner
    draw.polygon([
        (cx, cy - s//4), (cx - s//5, cy + s//4), (cx, cy + s//3), (cx + s//5, cy + s//4)
    ], fill=colors[2])


def draw_moon(draw, cx, cy, radius, fill, phase='crescent'):
    """Draw a moon. phase: 'full', 'crescent', 'half'."""
    draw_circle(draw, cx, cy, radius, fill)
    if phase == 'crescent':
        # Cut out part for crescent
        draw_circle(draw, cx + radius//2, cy, radius - 1, (0, 0, 0, 0))
    elif phase == 'half':
        draw.rectangle([cx, cy - radius, cx + radius, cy + radius], fill=(0, 0, 0, 0))


def draw_sun(draw, cx, cy, radius, fill, ray_color=None):
    """Draw a sun with rays."""
    if ray_color is None:
        ray_color = fill
    # Rays
    for i in range(8):
        import math
        angle = i * math.pi / 4
        x1 = cx + int((radius + 2) * math.cos(angle))
        y1 = cy + int((radius + 2) * math.sin(angle))
        x2 = cx + int((radius + 5) * math.cos(angle))
        y2 = cy + int((radius + 5) * math.sin(angle))
        draw.line([(x1, y1), (x2, y2)], fill=ray_color, width=2)
    # Center
    draw_circle(draw, cx, cy, radius, fill)


def draw_lightning(draw, cx, cy, size, fill):
    """Draw a lightning bolt."""
    s = size
    draw.polygon([
        (cx + s//3, cy - s), (cx - s//3, cy), (cx, cy),
        (cx - s//3, cy + s), (cx + s//3, cy), (cx, cy)
    ], fill=fill)


def draw_drop(draw, cx, cy, size, fill):
    """Draw a teardrop/water drop."""
    s = size
    # Bottom circle
    draw.ellipse([cx - s//2, cy, cx + s//2, cy + s], fill=fill)
    # Top point
    draw.polygon([(cx, cy - s//2), (cx - s//2, cy + s//3), (cx + s//2, cy + s//3)], fill=fill)


def draw_note(draw, cx, cy, size, fill):
    """Draw a musical note."""
    s = size
    # Note head
    draw.ellipse([cx - s//2, cy + s//3, cx + s//3, cy + s], fill=fill)
    # Stem
    draw.rectangle([cx + s//4, cy - s, cx + s//3, cy + s//2], fill=fill)
    # Flag
    draw.polygon([(cx + s//3, cy - s), (cx + s, cy - s//2), (cx + s//3, cy)], fill=fill)


def draw_person(draw, cx, cy, size, fill):
    """Draw a simple person silhouette."""
    s = size
    # Head
    draw.ellipse([cx - s//3, cy - s, cx + s//3, cy - s//3], fill=fill)
    # Body
    draw.polygon([(cx, cy - s//3), (cx - s//2, cy + s), (cx + s//2, cy + s)], fill=fill)


def draw_skull(draw, cx, cy, size, fill, eye_color=None):
    """Draw a skull."""
    s = size
    if eye_color is None:
        eye_color = Colors.GRAY_DARK
    # Head
    draw.ellipse([cx - s, cy - s, cx + s, cy + s//2], fill=fill)
    # Jaw
    draw.ellipse([cx - s//2, cy, cx + s//2, cy + s], fill=fill)
    # Eyes
    draw.ellipse([cx - s//2 - 2, cy - s//3, cx - 2, cy + s//4], fill=eye_color)
    draw.ellipse([cx + 2, cy - s//3, cx + s//2 + 2, cy + s//4], fill=eye_color)


def draw_cloud(draw, cx, cy, size, fill):
    """Draw a fluffy cloud."""
    s = size
    draw.ellipse([cx - s, cy - s//3, cx - s//3, cy + s//2], fill=fill)
    draw.ellipse([cx - s//2, cy - s//2, cx + s//2, cy + s//3], fill=fill)
    draw.ellipse([cx + s//3, cy - s//3, cx + s, cy + s//2], fill=fill)
    draw.ellipse([cx - s//2, cy, cx + s//2, cy + s//2], fill=fill)


def draw_tree(draw, cx, cy, size, leaf_color, trunk_color=None):
    """Draw a simple tree."""
    s = size
    if trunk_color is None:
        trunk_color = Colors.BROWN
    # Trunk
    draw.rectangle([cx - s//6, cy + s//3, cx + s//6, cy + s], fill=trunk_color)
    # Foliage (triangle)
    draw.polygon([(cx, cy - s), (cx - s, cy + s//2), (cx + s, cy + s//2)], fill=leaf_color)


def draw_mountain(draw, cx, cy, size, fill, snow_color=None):
    """Draw a mountain with optional snow cap."""
    s = size
    # Mountain body
    draw.polygon([(cx, cy - s), (cx - s, cy + s), (cx + s, cy + s)], fill=fill)
    # Snow cap
    if snow_color:
        draw.polygon([(cx, cy - s), (cx - s//3, cy - s//3), (cx + s//3, cy - s//3)], fill=snow_color)


def draw_house(draw, cx, cy, size, wall_color, roof_color):
    """Draw a simple house."""
    s = size
    # Walls
    draw.rectangle([cx - s//2, cy, cx + s//2, cy + s], fill=wall_color)
    # Roof
    draw.polygon([(cx, cy - s//2), (cx - s//2 - 2, cy), (cx + s//2 + 2, cy)], fill=roof_color)


def draw_eye(draw, cx, cy, size, white_color, iris_color, pupil_color=None):
    """Draw an eye."""
    s = size
    if pupil_color is None:
        pupil_color = Colors.GRAY_DARK
    # White
    draw.ellipse([cx - s, cy - s//2, cx + s, cy + s//2], fill=white_color)
    # Iris
    draw.ellipse([cx - s//2, cy - s//3, cx + s//2, cy + s//3], fill=iris_color)
    # Pupil
    draw.ellipse([cx - s//4, cy - s//5, cx + s//4, cy + s//5], fill=pupil_color)


def draw_cross(draw, cx, cy, size, fill, width=None):
    """Draw a cross/plus."""
    s = size
    w = width or max(2, s // 3)
    draw.rectangle([cx - w//2, cy - s, cx + w//2, cy + s], fill=fill)
    draw.rectangle([cx - s, cy - w//2, cx + s, cy + w//2], fill=fill)


def draw_x(draw, cx, cy, size, fill, width=2):
    """Draw an X mark."""
    s = size
    draw.line([(cx - s, cy - s), (cx + s, cy + s)], fill=fill, width=width)
    draw.line([(cx + s, cy - s), (cx - s, cy + s)], fill=fill, width=width)


def draw_arrow(draw, cx, cy, size, fill, direction='up'):
    """Draw an arrow pointing in direction (up/down/left/right)."""
    s = size
    if direction == 'up':
        draw.polygon([(cx, cy - s), (cx - s, cy + s//2), (cx + s, cy + s//2)], fill=fill)
        draw.rectangle([cx - s//3, cy + s//2, cx + s//3, cy + s], fill=fill)
    elif direction == 'down':
        draw.polygon([(cx, cy + s), (cx - s, cy - s//2), (cx + s, cy - s//2)], fill=fill)
        draw.rectangle([cx - s//3, cy - s, cx + s//3, cy - s//2], fill=fill)
    elif direction == 'left':
        draw.polygon([(cx - s, cy), (cx + s//2, cy - s), (cx + s//2, cy + s)], fill=fill)
        draw.rectangle([cx + s//2, cy - s//3, cx + s, cy + s//3], fill=fill)
    elif direction == 'right':
        draw.polygon([(cx + s, cy), (cx - s//2, cy - s), (cx - s//2, cy + s)], fill=fill)
        draw.rectangle([cx - s, cy - s//3, cx - s//2, cy + s//3], fill=fill)


def draw_globe(draw, cx, cy, radius, ocean_color, land_color):
    """Draw a simple globe/earth."""
    # Ocean
    draw_circle(draw, cx, cy, radius, ocean_color)
    # Simplified continents
    r = radius
    draw.ellipse([cx - r//2, cy - r//2, cx, cy + r//4], fill=land_color)
    draw.ellipse([cx + r//4, cy - r//3, cx + r, cy + r//2], fill=land_color)


def draw_gear(draw, cx, cy, size, fill):
    """Draw a gear/cog."""
    import math
    s = size
    teeth = 8
    outer_r = s
    inner_r = s * 0.6
    pts = []
    for i in range(teeth * 2):
        r = outer_r if i % 2 == 0 else inner_r
        angle = i * math.pi / teeth
        pts.append((cx + r * math.cos(angle), cy + r * math.sin(angle)))
    draw.polygon(pts, fill=fill)
    # Center hole
    draw_circle(draw, cx, cy, s // 3, (0, 0, 0, 0))


def draw_crown(draw, cx, cy, size, fill):
    """Draw a crown."""
    s = size
    # Base
    draw.rectangle([cx - s, cy + s//3, cx + s, cy + s], fill=fill)
    # Points
    draw.polygon([(cx - s, cy + s//3), (cx - s, cy - s//2), (cx - s//2, cy)], fill=fill)
    draw.polygon([(cx - s//2, cy), (cx, cy - s), (cx + s//2, cy)], fill=fill)
    draw.polygon([(cx + s//2, cy), (cx + s, cy - s//2), (cx + s, cy + s//3)], fill=fill)


def draw_diamond(draw, cx, cy, size, fill):
    """Draw a diamond shape."""
    s = size
    draw.polygon([(cx, cy - s), (cx - s, cy), (cx, cy + s), (cx + s, cy)], fill=fill)


def draw_horns(draw, cx, cy, size, fill):
    """Draw devil/demon horns."""
    s = size
    # Left horn
    draw.polygon([(cx - s//2, cy + s//2), (cx - s, cy - s), (cx - s//4, cy)], fill=fill)
    # Right horn
    draw.polygon([(cx + s//2, cy + s//2), (cx + s, cy - s), (cx + s//4, cy)], fill=fill)


def draw_halo(draw, cx, cy, radius, fill, width=2):
    """Draw a halo/ring above something."""
    draw.arc([cx - radius, cy - radius//2, cx + radius, cy + radius//2], 0, 360, fill=fill, width=width)


def draw_wings(draw, cx, cy, size, fill):
    """Draw a pair of wings."""
    s = size
    # Left wing
    draw.ellipse([cx - s * 2, cy - s//2, cx, cy + s//2], fill=fill)
    # Right wing
    draw.ellipse([cx, cy - s//2, cx + s * 2, cy + s//2], fill=fill)


# =============================================================================
# ICON CREATION FRAMEWORK
# =============================================================================

def create_icon(name, draw_func):
    """Create a 16x16 transparent PNG icon."""
    img = Image.new('RGBA', (16, 16), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    draw_func(draw, img)
    filepath = os.path.join(OUTPUT_DIR, f"{name}.png")
    img.save(filepath, 'PNG')
    print(f"Created: {name}.png")


def generate_all_icons():
    """Generate all icons in the SONGS list."""
    if not SONGS:
        print("No songs defined in SONGS list. See icon_generator_instructions.md")
        return

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    for name, draw_func in SONGS:
        create_icon(name, draw_func)
    print(f"\nCreated {len(SONGS)} icons in {OUTPUT_DIR}")


# =============================================================================
# SONG-SPECIFIC DRAW FUNCTIONS - Claude fills these in
# =============================================================================

# Example:
# def draw_example_song(draw, img):
#     draw_flame(draw, 8, 8, 6, (Colors.RED, Colors.ORANGE, Colors.YELLOW))
#     draw_star(draw, 8, 3, 3, Colors.GOLD)


# =============================================================================
# MAIN
# =============================================================================

if __name__ == '__main__':
    generate_all_icons()
