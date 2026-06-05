#!/usr/bin/env python3
"""
Color Palette Extractor
Extract dominant colors from images and generate beautiful palettes
"""

import argparse
import json
import sys
from pathlib import Path
from typing import List, Tuple
import colorsys

try:
    from PIL import Image
    import numpy as np
    from sklearn.cluster import KMeans
except ImportError:
    print("❌ Missing dependencies. Install with: pip install pillow scikit-learn numpy")
    sys.exit(1)


class ColorPalette:
    def __init__(self, image_path: str, n_colors: int = 5, algorithm: str = "kmeans"):
        self.image_path = image_path
        self.n_colors = n_colors
        self.algorithm = algorithm
        self.colors = []
        
    def extract_colors(self) -> List[Tuple[Tuple[int, int, int], float]]:
        """Extract dominant colors from image"""
        try:
            img = Image.open(self.image_path)
            img = img.convert('RGB')
            
            # Resize for faster processing
            img.thumbnail((300, 300))
            
            # Convert to numpy array
            pixels = np.array(img).reshape(-1, 3)
            
            if self.algorithm == "kmeans":
                return self._kmeans_extract(pixels)
            elif self.algorithm == "mediancut":
                return self._mediancut_extract(pixels)
            else:  # octree
                return self._octree_extract(pixels)
                
        except Exception as e:
            print(f"❌ Error processing image: {e}")
            sys.exit(1)
    
    def _kmeans_extract(self, pixels: np.ndarray) -> List[Tuple[Tuple[int, int, int], float]]:
        """Extract colors using K-means clustering"""
        kmeans = KMeans(n_clusters=self.n_colors, random_state=42, n_init=10)
        kmeans.fit(pixels)
        
        colors = kmeans.cluster_centers_.astype(int)
        labels = kmeans.labels_
        
        # Calculate percentages
        unique, counts = np.unique(labels, return_counts=True)
        percentages = (counts / len(labels)) * 100
        
        result = []
        for i, color in enumerate(colors):
            result.append((tuple(color), percentages[i]))
        
        return sorted(result, key=lambda x: x[1], reverse=True)
    
    def _mediancut_extract(self, pixels: np.ndarray) -> List[Tuple[Tuple[int, int, int], float]]:
        """Extract colors using median cut algorithm"""
        # Simplified median cut implementation
        return self._kmeans_extract(pixels)  # Fallback to kmeans for now
    
    def _octree_extract(self, pixels: np.ndarray) -> List[Tuple[Tuple[int, int, int], float]]:
        """Extract colors using octree quantization"""
        # Use PIL's quantize method
        img = Image.fromarray(pixels.reshape((-1, 1, 3)).astype('uint8'))
        img = img.quantize(colors=self.n_colors, method=2)
        img = img.convert('RGB')
        
        # Get color histogram
        colors_array = np.array(img).reshape(-1, 3)
        unique_colors, counts = np.unique(colors_array, axis=0, return_counts=True)
        
        percentages = (counts / len(colors_array)) * 100
        
        result = []
        for i, color in enumerate(unique_colors[:self.n_colors]):
            result.append((tuple(color), percentages[i]))
        
        return sorted(result, key=lambda x: x[1], reverse=True)


def rgb_to_hex(rgb: Tuple[int, int, int]) -> str:
    """Convert RGB to hex color"""
    return f"#{rgb[0]:02X}{rgb[1]:02X}{rgb[2]:02X}"


def rgb_to_hsl(rgb: Tuple[int, int, int]) -> Tuple[int, int, int]:
    """Convert RGB to HSL"""
    r, g, b = rgb[0] / 255.0, rgb[1] / 255.0, rgb[2] / 255.0
    h, l, s = colorsys.rgb_to_hls(r, g, b)
    return (int(h * 360), int(s * 100), int(l * 100))


def sort_colors(colors: List[Tuple[Tuple[int, int, int], float]], sort_by: str):
    """Sort colors by specified criteria"""
    if sort_by == "dominance":
        return colors  # Already sorted by percentage
    elif sort_by == "hue":
        return sorted(colors, key=lambda x: rgb_to_hsl(x[0])[0])
    elif sort_by == "brightness":
        return sorted(colors, key=lambda x: sum(x[0]) / 3, reverse=True)
    elif sort_by == "saturation":
        return sorted(colors, key=lambda x: rgb_to_hsl(x[0])[1], reverse=True)
    return colors


def print_palette(colors: List[Tuple[Tuple[int, int, int], float]], image_path: str):
    """Print colored palette to terminal"""
    print(f"\n🎨 Color Palette Extracted from {Path(image_path).name}\n")
    
    for i, (color, percentage) in enumerate(colors, 1):
        hex_color = rgb_to_hex(color)
        hsl = rgb_to_hsl(color)
        
        # Create color block (ANSI 24-bit color)
        color_block = f"\033[48;2;{color[0]};{color[1]};{color[2]}m      \033[0m"
        
        # Create percentage bar
        bar_length = int(percentage / 100 * 20)
        bar = "█" * bar_length
        
        print(f"{hex_color} {color_block} RGB{color} HSL({hsl[0]}, {hsl[1]}%, {hsl[2]}%) {bar} {percentage:.1f}%")


def export_json(colors: List[Tuple[Tuple[int, int, int], float]], image_path: str, output: str):
    """Export palette as JSON"""
    data = {
        "source": Path(image_path).name,
        "colors": [
            {
                "hex": rgb_to_hex(color),
                "rgb": list(color),
                "hsl": list(rgb_to_hsl(color)),
                "percentage": round(percentage, 2)
            }
            for color, percentage in colors
        ]
    }
    
    with open(output, 'w') as f:
        json.dump(data, f, indent=2)
    
    print(f"✅ Palette exported to {output}")


def export_css(colors: List[Tuple[Tuple[int, int, int], float]], output: str):
    """Export palette as CSS variables"""
    css = ":root {\n"
    for i, (color, _) in enumerate(colors, 1):
        css += f"  --color-{i}: {rgb_to_hex(color)};\n"
    css += "}\n"
    
    with open(output, 'w') as f:
        f.write(css)
    
    print(f"✅ Palette exported to {output}")


def export_svg(colors: List[Tuple[Tuple[int, int, int], float]], output: str):
    """Export palette as SVG"""
    width = len(colors) * 100
    height = 100
    
    svg = f'<svg width="{width}" height="{height}" xmlns="http://www.w3.org/2000/svg">\n'
    
    for i, (color, _) in enumerate(colors):
        x = i * 100
        hex_color = rgb_to_hex(color)
        svg += f'  <rect x="{x}" y="0" width="100" height="100" fill="{hex_color}"/>\n'
        svg += f'  <text x="{x + 50}" y="55" text-anchor="middle" fill="white" font-family="monospace" font-size="12">{hex_color}</text>\n'
    
    svg += '</svg>'
    
    with open(output, 'w') as f:
        f.write(svg)
    
    print(f"✅ Palette exported to {output}")


def export_tailwind(colors: List[Tuple[Tuple[int, int, int], float]], output: str):
    """Export palette as Tailwind config"""
    config = {
        "theme": {
            "extend": {
                "colors": {
                    "palette": {
                        str(i): rgb_to_hex(color)
                        for i, (color, _) in enumerate(colors, 1)
                    }
                }
            }
        }
    }
    
    with open(output, 'w') as f:
        json.dump(config, f, indent=2)
    
    print(f"✅ Palette exported to {output}")


def main():
    parser = argparse.ArgumentParser(
        description="🎨 Extract color palettes from images",
        formatter_class=argparse.RawDescriptionHelpFormatter
    )
    
    parser.add_argument("image", help="Path to image file")
    parser.add_argument("-n", "--colors", type=int, default=5, help="Number of colors to extract (default: 5)")
    parser.add_argument("-a", "--algorithm", choices=["kmeans", "mediancut", "octree"], default="kmeans", help="Extraction algorithm (default: kmeans)")
    parser.add_argument("-s", "--sort", choices=["dominance", "hue", "brightness", "saturation"], default="dominance", help="Sort colors by (default: dominance)")
    parser.add_argument("-f", "--format", choices=["json", "css", "svg", "tailwind"], help="Export format")
    parser.add_argument("-o", "--output", help="Output file path")
    
    args = parser.parse_args()
    
    # Validate image path
    if not Path(args.image).exists():
        print(f"❌ Image not found: {args.image}")
        sys.exit(1)
    
    # Extract colors
    extractor = ColorPalette(args.image, args.colors, args.algorithm)
    colors = extractor.extract_colors()
    
    # Sort colors
    colors = sort_colors(colors, args.sort)
    
    # Print to terminal
    print_palette(colors, args.image)
    
    # Export if requested
    if args.format and args.output:
        if args.format == "json":
            export_json(colors, args.image, args.output)
        elif args.format == "css":
            export_css(colors, args.output)
        elif args.format == "svg":
            export_svg(colors, args.output)
        elif args.format == "tailwind":
            export_tailwind(colors, args.output)


if __name__ == "__main__":
    main()
