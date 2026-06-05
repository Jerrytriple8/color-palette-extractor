# Color Palette Extractor Examples

## Example Images

This directory contains sample images for testing the color palette extractor.

You can test with any image file:
- PNG, JPG, WEBP, GIF formats supported
- Works best with images that have distinct color themes
- Larger images are automatically resized for faster processing

## Try These Commands

```bash
# Extract 5 colors from a sunset photo
python palette.py examples/sunset.jpg

# Extract 8 colors and export as JSON
python palette.py examples/logo.png -n 8 -f json -o palette.json

# Extract colors sorted by hue (rainbow order)
python palette.py examples/artwork.jpg -s hue

# Generate CSS variables from brand colors
python palette.py examples/brand.png -f css -o brand-colors.css
```

## Sample Output

For a sunset image, you might get:
- #FF6B35 (orange) - 32%
- #F7931E (yellow-orange) - 24%
- #004E89 (deep blue) - 18%
- #1B1B3A (dark purple) - 15%
- #FFB997 (peach) - 11%

Upload your own images to the `examples/` directory and experiment!
