#!/usr/bin/env python3
"""
Color Palette Generator CLI
Generate beautiful color palettes with various algorithms
"""

import argparse
import colorsys
import json
import random
import sys
from typing import List, Tuple


class Color:
    """Represents a color with conversion methods"""
    
    def __init__(self, r: int, g: int, b: int):
        self.r = max(0, min(255, r))
        self.g = max(0, min(255, g))
        self.b = max(0, min(255, b))
    
    @classmethod
    def from_hex(cls, hex_color: str) -> 'Color':
        """Create Color from hex string"""
        hex_color = hex_color.lstrip('#')
        if len(hex_color) == 3:
            hex_color = ''.join([c*2 for c in hex_color])
        r = int(hex_color[0:2], 16)
        g = int(hex_color[2:4], 16)
        b = int(hex_color[4:6], 16)
        return cls(r, g, b)
    
    def to_hex(self) -> str:
        """Convert to hex string"""
        return f"#{self.r:02x}{self.g:02x}{self.b:02x}"
    
    def to_rgb(self) -> str:
        """Convert to RGB string"""
        return f"rgb({self.r}, {self.g}, {self.b})"
    
    def to_hsl(self) -> str:
        """Convert to HSL string"""
        h, l, s = colorsys.rgb_to_hls(self.r/255, self.g/255, self.b/255)
        return f"hsl({int(h*360)}, {int(s*100)}%, {int(l*100)}%)"
    
    def get_hsl_values(self) -> Tuple[float, float, float]:
        """Get HSL values as floats (0-1 range)"""
        h, l, s = colorsys.rgb_to_hls(self.r/255, self.g/255, self.b/255)
        return h, s, l
    
    @classmethod
    def from_hsl(cls, h: float, s: float, l: float) -> 'Color':
        """Create Color from HSL values (0-1 range)"""
        r, g, b = colorsys.hls_to_rgb(h, l, s)
        return cls(int(r*255), int(g*255), int(b*255))
    
    def to_ansi_bg(self) -> str:
        """Get ANSI escape code for background color"""
        return f"\033[48;2;{self.r};{self.g};{self.b}m"
    
    def __repr__(self):
        return self.to_hex()


class PaletteGenerator:
    """Generate color palettes with various algorithms"""
    
    def __init__(self, base_color: Color, seed: int = None):
        self.base_color = base_color
        if seed is not None:
            random.seed(seed)
    
    def analogous(self, size: int = 5) -> List[Color]:
        """Generate analogous colors (adjacent on color wheel)"""
        h, s, l = self.base_color.get_hsl_values()
        colors = []
        
        # Spread colors around base hue
        angle_step = 30 / 360  # 30 degrees in 0-1 range
        start_offset = -(size // 2) * angle_step
        
        for i in range(size):
            new_h = (h + start_offset + i * angle_step) % 1.0
            colors.append(Color.from_hsl(new_h, s, l))
        
        return colors
    
    def complementary(self) -> List[Color]:
        """Generate complementary colors (opposite on wheel)"""
        h, s, l = self.base_color.get_hsl_values()
        comp_h = (h + 0.5) % 1.0
        return [
            self.base_color,
            Color.from_hsl(comp_h, s, l)
        ]
    
    def triadic(self) -> List[Color]:
        """Generate triadic colors (evenly spaced on wheel)"""
        h, s, l = self.base_color.get_hsl_values()
        return [
            self.base_color,
            Color.from_hsl((h + 1/3) % 1.0, s, l),
            Color.from_hsl((h + 2/3) % 1.0, s, l)
        ]
    
    def tetradic(self) -> List[Color]:
        """Generate tetradic/square colors"""
        h, s, l = self.base_color.get_hsl_values()
        return [
            self.base_color,
            Color.from_hsl((h + 0.25) % 1.0, s, l),
            Color.from_hsl((h + 0.5) % 1.0, s, l),
            Color.from_hsl((h + 0.75) % 1.0, s, l)
        ]
    
    def monochromatic(self, size: int = 5) -> List[Color]:
        """Generate monochromatic variations (same hue, different lightness)"""
        h, s, l = self.base_color.get_hsl_values()
        colors = []
        
        # Generate lightness variations
        for i in range(size):
            # Spread from dark to light
            new_l = 0.2 + (0.6 * i / (size - 1)) if size > 1 else l
            colors.append(Color.from_hsl(h, s, new_l))
        
        return colors
    
    def random_palette(self, size: int = 5) -> List[Color]:
        """Generate random colors"""
        colors = []
        for _ in range(size):
            h = random.random()
            s = 0.5 + random.random() * 0.4  # 50-90% saturation
            l = 0.4 + random.random() * 0.3  # 40-70% lightness
            colors.append(Color.from_hsl(h, s, l))
        return colors


def preview_palette(colors: List[Color]):
    """Preview colors in terminal with ANSI colors"""
    print("\nColor Palette Preview:")
    print("=" * 60)
    
    # Color blocks
    for color in colors:
        print(f"{color.to_ansi_bg()}    \033[0m  {color.to_hex():12}  {color.to_rgb():20}  {color.to_hsl()}")
    
    print("=" * 60)


def export_palette(colors: List[Color], format: str) -> str:
    """Export palette in specified format"""
    if format == 'hex':
        return '\n'.join([c.to_hex() for c in colors])
    
    elif format == 'rgb':
        return '\n'.join([c.to_rgb() for c in colors])
    
    elif format == 'hsl':
        return '\n'.join([c.to_hsl() for c in colors])
    
    elif format == 'css':
        css_vars = []
        for i, color in enumerate(colors, 1):
            css_vars.append(f"  --color-{i}: {color.to_hex()};")
        return ":root {\n" + '\n'.join(css_vars) + "\n}"
    
    elif format == 'json':
        palette_data = []
        for i, color in enumerate(colors, 1):
            palette_data.append({
                'index': i,
                'hex': color.to_hex(),
                'rgb': {'r': color.r, 'g': color.g, 'b': color.b},
                'hsl': color.to_hsl()
            })
        return json.dumps(palette_data, indent=2)
    
    return '\n'.join([c.to_hex() for c in colors])


def main():
    parser = argparse.ArgumentParser(
        description='Generate beautiful color palettes',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  palette.py --base "#3498db" --scheme analogous --size 5
  palette.py --base "#e74c3c" --scheme complementary --format css
  palette.py --scheme random --size 8 --seed 42
        """
    )
    
    parser.add_argument('--base', default='#3498db', help='Base color in hex format (default: #3498db)')
    parser.add_argument('--scheme', choices=['analogous', 'complementary', 'triadic', 'tetradic', 'monochromatic', 'random'],
                        default='analogous', help='Color scheme algorithm (default: analogous)')
    parser.add_argument('--size', type=int, default=5, help='Number of colors in palette (default: 5)')
    parser.add_argument('--format', choices=['hex', 'rgb', 'hsl', 'css', 'json'],
                        default='hex', help='Output format (default: hex)')
    parser.add_argument('--seed', type=int, help='Random seed for reproducible palettes')
    parser.add_argument('--no-preview', action='store_true', help='Skip terminal preview')
    
    args = parser.parse_args()
    
    # Parse base color
    try:
        base_color = Color.from_hex(args.base)
    except Exception as e:
        print(f"Error: Invalid hex color '{args.base}'", file=sys.stderr)
        sys.exit(1)
    
    # Generate palette
    generator = PaletteGenerator(base_color, seed=args.seed)
    
    if args.scheme == 'analogous':
        colors = generator.analogous(args.size)
    elif args.scheme == 'complementary':
        colors = generator.complementary()
    elif args.scheme == 'triadic':
        colors = generator.triadic()
    elif args.scheme == 'tetradic':
        colors = generator.tetradic()
    elif args.scheme == 'monochromatic':
        colors = generator.monochromatic(args.size)
    elif args.scheme == 'random':
        colors = generator.random_palette(args.size)
    else:
        colors = [base_color]
    
    # Preview in terminal
    if not args.no_preview:
        preview_palette(colors)
        print()
    
    # Export
    output = export_palette(colors, args.format)
    print(output)


if __name__ == '__main__':
    main()
