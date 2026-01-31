#!/usr/bin/env python3
"""
Generate printable cards from images with cut lines.

Usage:
    python card_generator.py input.png -o card.png
    python card_generator.py input.png -o card.png --color
    python card_generator.py input.png -o card.png --width 54 --height 85.6
    python card_generator.py input.png -o card.png --trim 2
"""

import argparse
from PIL import Image, ImageEnhance, ImageDraw


def create_card(input_path, output_path, width_mm=54, height_mm=85.6, trim_mm=0, dpi=300, color=False):
    """
    Create a printable card from an image.

    Args:
        input_path: Path to source image
        output_path: Path for output PNG
        width_mm: Card width in millimeters
        height_mm: Card height in millimeters
        trim_mm: Margin to trim from each edge (for rounded corners)
        dpi: Print resolution (default 300)
        color: If True, keep original colors; if False, convert to B&W
    """
    # Convert mm to pixels
    def mm_to_px(mm):
        return int(mm * dpi / 25.4)

    card_width = mm_to_px(width_mm)
    card_height = mm_to_px(height_mm)
    trim_px = mm_to_px(trim_mm)

    # Usable area after trim
    usable_width = card_width - (trim_px * 2)
    usable_height = card_height - (trim_px * 2)

    # Load image
    img = Image.open(input_path)
    if img.mode == 'RGBA':
        # Flatten transparency to white
        background = Image.new('RGB', img.size, (255, 255, 255))
        background.paste(img, mask=img.split()[3])
        img = background
    elif img.mode != 'RGB':
        img = img.convert('RGB')

    # Scale to fill usable width
    scale = usable_width / img.width
    new_height = int(img.height * scale)

    # If scaled height exceeds usable height, scale by height instead
    if new_height > usable_height:
        scale = usable_height / img.height
        new_width = int(img.width * scale)
        new_height = usable_height
    else:
        new_width = usable_width

    img_scaled = img.resize((new_width, new_height), Image.Resampling.LANCZOS)

    # Create card with white background
    card = Image.new('RGB', (card_width, card_height), (255, 255, 255))

    # Center image
    x = (card_width - new_width) // 2
    y = (card_height - new_height) // 2
    card.paste(img_scaled, (x, y))

    # Convert to B&W if not keeping color
    if not color:
        card = card.convert('L')
        enhancer = ImageEnhance.Contrast(card)
        card = enhancer.enhance(1.2)
        card = card.convert('RGB')

    # Add cut line
    draw = ImageDraw.Draw(card)
    draw.rectangle([0, 0, card_width - 1, card_height - 1], outline=(0, 0, 0), width=2)

    # Save with DPI metadata
    card.save(output_path, 'PNG', dpi=(dpi, dpi))

    print(f"Card created: {output_path}")
    print(f"  Size: {card_width}x{card_height}px ({width_mm}x{height_mm}mm)")
    print(f"  Trim margin: {trim_mm}mm ({trim_px}px per edge)")
    print(f"  Image area: {new_width}x{new_height}px")
    print(f"  DPI: {dpi}")
    print(f"  Color: {'yes' if color else 'B&W'}")


def main():
    parser = argparse.ArgumentParser(
        description='Generate printable cards from images with cut lines.'
    )
    parser.add_argument('input', help='Input image path')
    parser.add_argument('-o', '--output', required=True, help='Output PNG path')
    parser.add_argument('--width', type=float, default=54, help='Card width in mm (default: 54)')
    parser.add_argument('--height', type=float, default=85.6, help='Card height in mm (default: 85.6)')
    parser.add_argument('--trim', type=float, default=0, help='Trim margin in mm for rounded corners (default: 0)')
    parser.add_argument('--dpi', type=int, default=300, help='Print DPI (default: 300)')
    parser.add_argument('--color', action='store_true', help='Keep original colors (default: convert to B&W)')

    args = parser.parse_args()

    create_card(
        input_path=args.input,
        output_path=args.output,
        width_mm=args.width,
        height_mm=args.height,
        trim_mm=args.trim,
        dpi=args.dpi,
        color=args.color
    )


if __name__ == '__main__':
    main()
