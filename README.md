# Color Palette Generator CLI

A command-line tool for generating beautiful color palettes with various algorithms and export formats.

## Features

- Generate color palettes using multiple algorithms:
  - Analogous colors
  - Complementary colors
  - Triadic colors
  - Tetradic (square) colors
  - Monochromatic variations
  - Random palettes
- Export to multiple formats: HEX, RGB, HSL, CSS variables
- Preview colors in terminal with ANSI colors
- Adjustable palette sizes
- Seed-based generation for reproducible palettes

## Installation

```bash
pip install -r requirements.txt
```

## Usage

### Generate Analogous Palette
```bash
python palette.py --base "#3498db" --scheme analogous --size 5
```

### Generate Complementary Colors
```bash
python palette.py --base "#e74c3c" --scheme complementary
```

### Generate Random Palette
```bash
python palette.py --scheme random --size 8 --seed 42
```

### Export as CSS Variables
```bash
python palette.py --base "#2ecc71" --scheme triadic --format css
```

### Export as JSON
```bash
python palette.py --base "#9b59b6" --scheme tetradic --format json
```

## Color Schemes

- **analogous**: Colors adjacent on the color wheel (harmonious)
- **complementary**: Opposite colors on the wheel (high contrast)
- **triadic**: Three colors evenly spaced on the wheel
- **tetradic**: Four colors forming a square on the wheel
- **monochromatic**: Variations of a single hue (different lightness)
- **random**: Randomly generated colors with optional seed

## Output Formats

- **hex**: `#3498db` (default)
- **rgb**: `rgb(52, 152, 219)`
- **hsl**: `hsl(204, 70%, 53%)`
- **css**: CSS custom properties
- **json**: JSON array of color objects

## Examples

```bash
# Generate a 5-color analogous palette
python palette.py --base "#ff6b6b" --scheme analogous --size 5

# Complementary colors in RGB format
python palette.py --base "#4ecdc4" --scheme complementary --format rgb

# Reproducible random palette
python palette.py --scheme random --size 6 --seed 12345

# Monochromatic palette as CSS variables
python palette.py --base "#f39c12" --scheme monochromatic --size 7 --format css
```

## License

MIT License
