# Plexus: Evolution of Scalability

A concise Marp presentation explaining the evolution of the Plexus processing system.

## Quick Start

```bash
# Generate the 2 matplotlib charts
python generate_images.py

# Generate HTML presentation
marp slides.md -o presentation.html --allow-local-files

# Generate PDF presentation
marp slides.md -o presentation.pdf --allow-local-files

# Open in browser
open presentation.html
```

## File Structure

```
.
├── slides.md                  # Main presentation (Markdown source)
├── generate_images.py         # Generates 2 matplotlib charts
├── images/                    # Generated charts
│   ├── latency-under-load.png
│   └── autoscaling-comparison.png
├── diagrams/                  # Your Excalidraw diagrams go here
│   └── README.md
├── presentation.html          # Generated HTML presentation
├── presentation.pdf           # Generated PDF presentation
└── README.md                  # This file
```

## Adding Your Own Diagrams

1. Create diagrams in [Excalidraw](https://excalidraw.com)
2. Export as PNG or SVG
3. Save to the `diagrams/` folder
4. Reference in `slides.md`:

```markdown
---

![bg right:50% 90%](diagrams/your-diagram.png)

# Your Slide Title

Content here...
```

## Editing the Presentation

Edit `slides.md` - it's just markdown!

- Separate slides with `---`
- Use `<!-- _class: lead -->` for title slides
- Add images with `![](path/to/image.png)`
- Use `![bg right:50% 90%](image.png)` for split-screen layouts

After editing, regenerate:

```bash
# HTML version
marp slides.md -o presentation.html --allow-local-files

# PDF version
marp slides.md -o presentation.pdf --allow-local-files

# Both at once
marp slides.md -o presentation.html --allow-local-files && \
marp slides.md -o presentation.pdf --allow-local-files
```

## VS Code Extension (Optional)

Install [Marp for VS Code](https://marketplace.visualstudio.com/items?itemName=marp-team.marp-vscode) for live preview while editing.

## Presentation Controls

- **Arrow Keys** or **Space**: Navigate slides
- **F**: Fullscreen mode

## Current Slide Count

**13 slides** - short and focused for a wide audience

## Visualizations

**2 matplotlib charts** (auto-generated):
- Non-linear latency growth under load
- Auto-scaling response comparison (K8s vs Lambda)

**Custom diagrams** (you create in Excalidraw):
- Add to `diagrams/` folder as needed
