# Project: Album Tools

## Available Tools

### Icon Generator
When asked to create icons for songs/albums:
- Read `icon_generator_instructions.md` for full guidelines
- Use `icon_generator_template.py` as the base
- Helpers and color palette are pre-defined

### Card Generator
When asked to create printable cards from images:
```bash
python card_generator.py input.png -o output.png [--width MM] [--height MM] [--trim MM]
```
- Converts to B&W for printing
- Adds cut lines
- Default size: 54x85.6mm (standard card)
