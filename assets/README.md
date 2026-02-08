# Assets Directory

Place your test images here for the vision examples.

## Supported Formats

- `.jpg` / `.jpeg`
- `.png`
- `.gif`
- `.webp`

## Suggested Test Images

To try all the vision examples, add:

1. **General photo** (`sample_image.jpg`)
   - Any photo: landscape, object, person, etc.
   - Used for: `python cli.py vision describe assets/sample_image.jpg`

2. **Chart or diagram** (`chart_example.png`)
   - Screenshot of a chart, graph, or diagram
   - Used for: `python cli.py vision extract-text assets/chart_example.png`

3. **Two similar images** for comparison
   - Any two related images to compare
   - Used for: `python cli.py vision compare assets/image1.jpg assets/image2.jpg`

## Quick Ways to Get Test Images

1. **Take screenshots** of charts, text, or diagrams on your screen
2. **Download sample images** from free stock photo sites
3. **Use existing photos** from your computer
4. **Create simple images** with text in any image editor

## Example Commands

Once you've added images here:

```bash
# Describe any image
python cli.py vision describe assets/your_image.jpg

# Compare two images
python cli.py vision compare assets/photo1.jpg assets/photo2.png

# Extract text/data
python cli.py vision extract-text assets/screenshot.png
```

## Note

Images are not included in this repository to keep it lightweight. Add your own images to this directory to test the vision capabilities!
