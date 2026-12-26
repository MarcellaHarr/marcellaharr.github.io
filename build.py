# build.py
# Generates a styled repo page from meta.yml and content.md
# Usage: python build.py <project-name>

import sys
import shutil
from pathlib import Path

import re

import yaml
import markdown as md_lib
from PIL import Image

TEMPLATES_DIR  = Path('_templates')
PROJECTS_DIR   = Path('_projects')
OUTPUT_DIR     = Path('repos')
ASSETS_IMG_DIR = Path('assets') / 'img'

# Accent color per repo landing page (matches each page's existing card styling).
REPO_PAGE_ACCENTS = {
    'r-studio.html':     '#CD8827',
    'excel.html':        '#CD8827',
    'web-dev.html':      '#B6401E',
    'sql-repo.html':     '#CD8827',
    'jupyter.html':      '#CD8827',
    'education.html':    '#CD8827',
    'follow-along.html': '#CD8827',
}

CARD_INSERT_MARKER = '<!--BUILD:INSERT-->'

# An image counts as transparent when more than this share of its pixels is see-through.
# (Many PNGs carry an alpha channel but are fully solid, so the file type alone isn't enough.)
TRANSPARENT_SHARE = 0.05


# --- Transparency check ---
# Python decides WHICH images need theme help; blog.css decides HOW they look.

def is_transparent(image_path):
    try:
        with Image.open(image_path) as img:
            alpha = img.convert('RGBA').getchannel('A')
    except OSError:  # missing file, or a format Pillow can't read (e.g. SVG)
        return False
    see_through = sum(alpha.histogram()[:128])
    return see_through / (alpha.width * alpha.height) > TRANSPARENT_SHARE


def tag_transparent_charts(content_html, project_name, copied_images):
    # Adds class="chart-transparent" to this project's transparent write-up images
    prefix = f'../assets/img/{project_name}/'

    def add_class(match):
        name = match.group(1)
        if name in copied_images and is_transparent(ASSETS_IMG_DIR / project_name / name):
            print(f'  Transparent chart, flips in dark theme: {name}')
            return match.group(0).replace('<img ', '<img class="chart-transparent" ', 1)
        return match.group(0)

    return re.sub(rf'<img [^>]*src="{re.escape(prefix)}([^"]+)"[^>]*>', add_class, content_html)


# --- Content parser ---

def parse_content(content_md):
    # Strip template preamble — find the first ## heading at the START of a line
    match = re.search(r'^## ', content_md, re.MULTILINE)
    if match:
        content_md = content_md[match.start():]

    draft_count = content_md.count('[DRAFT]')
    if draft_count:
        print(f'  Note: {draft_count} [DRAFT] section(s) still in content.md')

    return md_lib.markdown(content_md, extensions=['extra'])


# --- Resources panel builder ---

def build_caption_line(r):
    role    = r.get('role', '')
    date    = r.get('date', '')
    caption = r.get('caption', '')

    parts = []
    if role:
        parts.append(f'{role}: {date}' if date else role)
    elif date:
        parts.append(date)
    if caption:
        parts.append(caption)
    return ' | '.join(parts)


def build_resources_html(resources, project_name, copied_images):
    if not resources:
        return '<li><p class="text-body-secondary fst-italic">No resources listed.</p></li>'
    items = []
    for r in resources:
        title = r.get('title', 'Resource')
        url   = r.get('url', '#')
        image = r.get('image')
        card_class = 'resource-image-card'

        if image and image in copied_images:
            image_src = f'../assets/img/{project_name}/{image}'
            wants_flip = r.get('dark_logo') == 'invert'
            if is_transparent(ASSETS_IMG_DIR / project_name / image):
                card_class += ' logo-transparent'
                if wants_flip:
                    card_class += ' logo-invert'
            elif wants_flip:
                print(f"  Warning: '{image}' has a solid background, so dark_logo: invert was ignored.")
        else:
            if image:
                print(f"  Warning: resource image '{image}' not found among copied images. Using placeholder.")
            image_src = '../assets/img/recent-posts-thumbnail.gif'

        caption_line = build_caption_line(r)

        items.append(
            f'                <li>\n'
            f'                  <div class="resource-row border-top">\n'
            f'                    <div class="resource-name">\n'
            f'                      <a href="{url}" target="_blank" class="link-body-emphasis text-decoration-none">{title}</a>\n'
            f'                    </div>\n'
            f'                    <div class="resource-media">\n'
            f'                      <span class="{card_class}">\n'
            f'                        <img src="{image_src}" alt="{title}" />\n'
            f'                      </span>\n'
            f'                      <small class="resource-caption text-body-secondary">{caption_line}</small>\n'
            f'                    </div>\n'
            f'                  </div>\n'
            f'                </li>'
        )
    return '\n'.join(items)


# --- Image copier ---

def copy_images(project_dir, project_name):
    image_extensions = {'.png', '.jpg', '.jpeg', '.gif', '.svg', '.webp'}
    dest_dir = ASSETS_IMG_DIR / project_name
    copied = []
    for file_path in sorted(project_dir.iterdir()):
        if file_path.name.startswith('._'):
            continue
        if file_path.suffix.lower() in image_extensions:
            dest_dir.mkdir(parents=True, exist_ok=True)
            shutil.copy2(file_path, dest_dir / file_path.name)
            copied.append(file_path.name)
    return copied


# --- Landing page card builder ---

def build_card_html(project_name, title, description, thumbnail_src, accent_color):
    marker = f'<!--BUILD:CARD:{project_name}-->'
    return (
        f'      {marker}\n'
        f'      <div class="col-md-6">\n'
        f'        <div class="row g-0 card border-light rounded overflow-hidden flex-md-row mb-4 shadow-sm h-md-250 position-relative">\n'
        f'          <div class="col p-4 d-flex flex-column position-static">\n'
        f'            <h3 class="mb-0">{title}</h3>\n'
        f'            <div class="mb-1 text-body-secondary">\n'
        f'              <hr />\n'
        f'            </div>\n'
        f'            <p class="card-text mb-auto">\n'
        f'              {description}\n'
        f'            </p>\n'
        f'            <a\n'
        f'              href="./repos/{project_name}.html"\n'
        f'              class="icon-link gap-1 icon-link-hover stretched-link"\n'
        f'              style="color: {accent_color} !important; text-decoration:underline !important;"\n'
        f'            >\n'
        f'              Continue reading\n'
        f'              <svg class="bi">\n'
        f'                <use xlink:href="#chevron-right"></use>\n'
        f'              </svg>\n'
        f'            </a>\n'
        f'          </div>\n'
        f'          <div class="col-auto d-none d-lg-block">\n'
        f'            <div class="col-auto d-none d-lg-block">\n'
        f'              <img\n'
        f'                src="{thumbnail_src}"\n'
        f'                alt="{title}"\n'
        f'                width="200"\n'
        f'                height="250"\n'
        f'                class="bd-placeholder-img"\n'
        f'                aria-label="Placeholder: Thumbnail"\n'
        f'                title="{title}"\n'
        f'              />\n'
        f'            </div>\n'
        f'          </div>\n'
        f'        </div>\n'
        f'      </div>\n'
        f'      {marker}'
    )


def update_landing_page(project_name, meta, copied_images):
    repo_page = meta.get('repo_page')
    if not repo_page:
        print('  Note: no repo_page set in meta.yml — skipping landing page card.')
        return

    repo_page_path = Path(repo_page)
    if repo_page not in REPO_PAGE_ACCENTS:
        print(f"  Warning: '{repo_page}' isn't a recognized/ready repo landing page. "
              f"Skipping card insert. Known pages: {', '.join(REPO_PAGE_ACCENTS)}")
        return
    if not repo_page_path.exists():
        print(f"  Warning: '{repo_page}' not found. Skipping card insert.")
        return

    thumbnail = meta.get('thumbnail')
    if thumbnail and thumbnail in copied_images:
        thumbnail_src = f'./assets/img/{project_name}/{thumbnail}'
    else:
        if thumbnail:
            print(f"  Warning: thumbnail '{thumbnail}' not found among copied images. Using placeholder.")
        thumbnail_src = 'https://placehold.co/200x250'

    card_html = build_card_html(
        project_name,
        meta.get('title', 'Untitled Project'),
        meta.get('description', ''),
        thumbnail_src,
        REPO_PAGE_ACCENTS[repo_page],
    )

    page_html = repo_page_path.read_text(encoding='utf-8')
    card_marker = f'<!--BUILD:CARD:{project_name}-->'
    existing_block = re.search(
        re.escape(card_marker) + r'.*?' + re.escape(card_marker),
        page_html, re.DOTALL
    )

    if existing_block:
        page_html = page_html[:existing_block.start()] + card_html + page_html[existing_block.end():]
        print(f'  Updated existing card on {repo_page}')
    elif CARD_INSERT_MARKER in page_html:
        page_html = page_html.replace(CARD_INSERT_MARKER, CARD_INSERT_MARKER + '\n' + card_html, 1)
        print(f'  Card added to {repo_page}')
    else:
        print(f"  Warning: '{CARD_INSERT_MARKER}' not found in {repo_page}. Skipping card insert.")
        return

    repo_page_path.write_text(page_html, encoding='utf-8')


# --- Main ---

def main():
    if len(sys.argv) < 2:
        print('Usage: python build.py <project-name>')
        sys.exit(1)

    project_name = sys.argv[1]
    project_dir  = PROJECTS_DIR / project_name

    if not project_dir.exists():
        print(f"Error: folder '_projects/{project_name}' not found.")
        sys.exit(1)

    # Read meta.yml
    meta_path = project_dir / 'meta.yml'
    if not meta_path.exists():
        print(f"Error: meta.yml not found. Copy _templates/meta.yml into _projects/{project_name}/ and fill it in.")
        sys.exit(1)
    with open(meta_path, encoding='utf-8') as f:
        meta = yaml.safe_load(f)

    # Read content.md
    content_path = project_dir / 'content.md'
    if not content_path.exists():
        print(f"Error: content.md not found. Copy _templates/content.md into _projects/{project_name}/ and write your content.")
        sys.exit(1)
    content_md = content_path.read_text(encoding='utf-8')

    # Copy images and report paths
    copied_images = copy_images(project_dir, project_name)
    if copied_images:
        print(f'  Images copied to assets/img/{project_name}/:')
        for img in copied_images:
            print(f'    ![alt text](../assets/img/{project_name}/{img})')

    # Build each HTML piece
    content_html   = parse_content(content_md)
    content_html   = tag_transparent_charts(content_html, project_name, copied_images)
    resources_html = build_resources_html(meta.get('resources', []), project_name, copied_images)

    title       = meta.get('title', 'Untitled Project')
    date        = meta.get('date', '')
    category    = meta.get('category', '')
    description = meta.get('description', '')
    github_url  = meta.get('github_url', '')

    default_color = {'light': '#712cf9', 'dark': '#712cf9'}
    colors = meta.get('colors', {})
    color_heading  = colors.get('heading', default_color)
    color_subtitle = colors.get('subtitle', default_color)
    color_accent   = colors.get('accent', default_color)

    date_line = str(date)
    if category:
        date_line += f' &nbsp;&middot;&nbsp; {category}'

    github_link = ''
    if github_url:
        github_link = f'<p><a href="{github_url}" target="_blank" style="color: #FFFFC0 !important;">View on GitHub &rarr;</a></p>'

    # Read page template
    template_path = TEMPLATES_DIR / 'page.html'
    if not template_path.exists():
        print("Error: _templates/page.html not found.")
        sys.exit(1)
    template = template_path.read_text(encoding='utf-8')

    # Fill in all placeholders
    html = (template
        .replace('{{BUILD_TITLE}}',         title)
        .replace('{{BUILD_DATE_CATEGORY}}', date_line)
        .replace('{{BUILD_DESCRIPTION}}',   description)
        .replace('{{BUILD_CONTENT}}',       content_html)
        .replace('{{BUILD_GITHUB}}',        github_link)
        .replace('{{BUILD_RESOURCES}}',     resources_html)
        .replace('{{BUILD_COLOR_HEADING_LIGHT}}',  color_heading['light'])
        .replace('{{BUILD_COLOR_HEADING_DARK}}',   color_heading['dark'])
        .replace('{{BUILD_COLOR_SUBTITLE_LIGHT}}', color_subtitle['light'])
        .replace('{{BUILD_COLOR_SUBTITLE_DARK}}',  color_subtitle['dark'])
        .replace('{{BUILD_COLOR_ACCENT_LIGHT}}',   color_accent['light'])
        .replace('{{BUILD_COLOR_ACCENT_DARK}}',    color_accent['dark'])
    )

    # Write output file
    OUTPUT_DIR.mkdir(exist_ok=True)
    output_path = OUTPUT_DIR / f'{project_name}.html'
    output_path.write_text(html, encoding='utf-8')

    print(f'  Page built: repos/{project_name}.html')

    update_landing_page(project_name, meta, copied_images)

    print(f'\nDone! Open repos/{project_name}.html in VS Code Live Server to preview.')


if __name__ == '__main__':
    main()
