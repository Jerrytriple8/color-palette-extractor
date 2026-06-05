# 🎨 Color Palette Extractor

A powerful CLI tool that extracts dominant colors from images and generates beautiful color palettes for designers and developers.

## Features

- 🖼️ Extract dominant colors from any image (PNG, JPG, WEBP, GIF)
- 🎨 Multiple extraction algorithms (k-means, median cut, octree)
- 📊 Export palettes in multiple formats (HEX, RGB, HSL, CSS, JSON, SVG)
- 🌈 Generate harmonious color schemes (complementary, analogous, triadic)
- 📏 Adjustable palette size (2-20 colors)
- 🎯 Sort colors by dominance, hue, brightness, or saturation
- 🖥️ Beautiful terminal color preview with ANSI colors
- ⚡ Fast processing with Pillow and scikit-learn

## Installation

```bash
pip install -r requirements.txt
```

## Usage

### Basic Usage

```bash
# Extract 5 dominant colors from an image
python palette.py image.jpg

# Specify number of colors
python palette.py image.jpg -n 8

# Choose extraction algorithm
python palette.py image.jpg -a kmeans
python palette.py image.jpg -a mediancut
python palette.py image.jpg -a octree
```

### Export Formats

```bash
# Export as JSON
python palette.py image.jpg -f json -o palette.json

# Export as CSS variables
python palette.py image.jpg -f css -o colors.css

# Export as SVG palette
python palette.py image.jpg -f svg -o palette.svg

# Export as Tailwind config
python palette.py image.jpg -f tailwind -o tailwind.json
```

### Color Sorting

```bash
# Sort by dominance (default)
python palette.py image.jpg -s dominance

# Sort by hue (rainbow order)
python palette.py image.jpg -s hue

# Sort by brightness
python palette.py image.jpg -s brightness

# Sort by saturation
python palette.py image.jpg -s saturation
```

### Generate Color Schemes

```bash
# Generate complementary colors
python palette.py image.jpg --scheme complementary

# Generate analogous colors
python palette.py image.jpg --scheme analogous

# Generate triadic colors
python palette.py image.jpg --scheme triadic
```

## Output Examples

### Terminal Output
```
🎨 Color Palette Extracted from image.jpg

#1A2B3C ██████ RGB(26, 43, 60)   HSL(210, 39%, 17%)  ███████████████ 28.5%
#4D5E6F ██████ RGB(77, 94, 111)  HSL(210, 18%, 37%)  ██████████ 19.2%
#7F8C99 ██████ RGB(127, 140, 153) HSL(210, 11%, 55%) ████████ 15.8%
#A1B2C3 ██████ RGB(161, 178, 195) HSL(210, 22%, 70%) ██████ 11.3%
#D4E1EE ██████ RGB(212, 225, 238) HSL(210, 50%, 88%) ████ 8.7%
```

### JSON Format
```json
{
  "source": "image.jpg",
  "algorithm": "kmeans",
  "colors": [
    {
      "hex": "#1A2B3C",
      "rgb": [26, 43, 60],
      "hsl": [210, 39, 17],
      "percentage": 28.5
    }
  ]
}
```

### CSS Format
```css
:root {
  --color-1: #1A2B3C;
  --color-2: #4D5E6F;
  --color-3: #7F8C99;
  --color-4: #A1B2C3;
  --color-5: #D4E1EE;
}
```

## Requirements

- Python 3.8+
- Pillow (image processing)
- scikit-learn (k-means clustering)
- numpy (color manipulation)

## How It Works

1. **Image Loading**: Opens and resizes the image for faster processing
2. **Color Extraction**: Uses clustering algorithms to find dominant colors
3. **Color Analysis**: Calculates color percentages and properties
4. **Sorting**: Orders colors based on chosen criteria
5. **Export**: Formats and outputs palette in desired format

## Algorithms

- **K-Means**: Fast, accurate, best for photos (default)
- **Median Cut**: Classic algorithm, good for illustrations
- **Octree**: Balanced approach, good for all image types

## Use Cases

- 🎨 Design inspiration and mood boards
- 🌐 Website color scheme generation
- 📱 App UI/UX color palette creation
- 🖌️ Brand color extraction from logos
- 🎬 Movie poster color analysis
- 📸 Photography color grading reference

## License

MIT License - feel free to use in your projects!

## Contributing

Contributions welcome! Open an issue or submit a PR.

---

Made with 🎨 by Jerrytriple8
