#!/usr/bin/env python3
"""Build the site: the pages of this directory as HTML, with the spec pages under specs/.

  docs/site.py            writes docs/_site/ (not kept in git)

The site is https://moogah.github.io/orchestrate/; orchestrate/docs/pages/publish.sh runs this and puts
docs/_site/ on gh-pages. Each org file here is one page, and README.org is the landing page: there is one
copy of each text, read on GitHub as org and on the site as HTML. The glossary page is the skill's own
orchestrate/docs/glossary.org. The spec pages are built first by orchestrate/docs/pages/build.py and copied
in as they are.

The pages of docs/visual/ are drawn by hand, each one HTML file with its own style and script. They are copied
to the site's root as they are, and the navigation links to the first of them.

Needs pandoc (org to HTML). A link is rewritten for the site: a page of this directory to its .html, a file
elsewhere in the repository to its page on GitHub, and an absolute link into the site to a relative one.
"""
import html, os, re, shutil, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = f"{HERE}/_site"
SPEC_PAGES = f"{ROOT}/orchestrate/docs/pages"
SITE = "https://moogah.github.io/orchestrate/"
REPO = "https://github.com/moogah/orchestrate"
GLOSSARY = "orchestrate/docs/glossary.org"
# The pages in reading order: (source relative to the repository, output name, the name in the navigation).
PAGES = [("docs/README.org", "index.html", "orchestrate"),
         ("docs/idea.org", "idea.html", "The idea"),
         ("docs/loop.org", "loop.html", "The loop"),
         ("docs/choices.org", "choices.html", "Choices"),
         ("docs/artifacts.org", "artifacts.html", "Artifacts"),
         ("docs/testing.org", "testing.html", "Testing"),
         ("docs/status.org", "status.html", "Status"),
         (GLOSSARY, "glossary.html", "Glossary"),
         ("docs/install.org", "install.html", "Install")]
OUT_OF = {src: out for src, out, _ in PAGES}
VISUAL = f"{HERE}/visual"
VISUAL_FIRST = ("process.html", "In pictures")    # the page of docs/visual/ the navigation links to, and its name there


def site_href(href, src):
    """href as the site needs it, for a link written in the org file src (a path from the repository root)."""
    if href.startswith(SITE):
        return href[len(SITE):] or "./"
    if re.match(r"[a-z]+:|#", href):
        return href
    target = os.path.normpath(os.path.join(os.path.dirname(src), href))
    if target in OUT_OF:
        return "./" if OUT_OF[target] == "index.html" else OUT_OF[target]
    if target == "README.org":
        return REPO
    kind = "tree" if href.endswith("/") or os.path.isdir(f"{ROOT}/{target}") else "blob"
    return f"{REPO}/{kind}/main/{target}"


def body_of(src):
    """(title, HTML) of an org file: its #+TITLE and pandoc's rendering, headings one level down, links for the site."""
    text = open(f"{ROOT}/{src}").read()
    m = re.search(r"^#\+TITLE:\s*(.+)$", text, re.M)
    title = m.group(1).strip() if m else os.path.basename(src)
    r = subprocess.run(["pandoc", "-f", "org", "-t", "html5", "--shift-heading-level-by=1", "--no-highlight"], input=text,
                       capture_output=True, text=True)
    if r.returncode:
        sys.exit(f"site.py: pandoc failed on {src}: {r.stderr.strip()}")
    out = re.sub(r'href="([^"]*)"', lambda m: f'href="{html.escape(site_href(html.unescape(m.group(1)), src))}"', r.stdout)
    out = out.replace("<table>", '<div class="scroll"><table>').replace("</table>", "</table></div>")
    return title, out


def build():
    if not shutil.which("pandoc"):
        sys.exit("site.py: pandoc is needed to turn the org pages into HTML")
    shutil.rmtree(OUT, ignore_errors=True)
    os.makedirs(f"{OUT}/specs")
    tpl = open(f"{HERE}/site.template.html").read()
    for src, out, name in PAGES:
        title, body = body_of(src)
        nav = " ".join('<a href="%s"%s>%s</a>' % ("./" if o == "index.html" else o, ' class="here"' if o == out else "",
                                                  html.escape(n)) for _, o, n in PAGES)
        nav += f' <a href="{VISUAL_FIRST[0]}">{html.escape(VISUAL_FIRST[1])}</a> <a href="specs/">Specs</a> <a href="{REPO}">GitHub</a>'
        page = (tpl.replace("{{title}}", html.escape(title if out == "index.html" else f"{title} · orchestrate"))
                .replace("{{h1}}", html.escape(title)).replace("{{nav}}", nav).replace("{{body}}", body)
                .replace("{{source}}", f"{REPO}/blob/main/{src}"))
        open(f"{OUT}/{out}", "w").write(page)
    v = 0
    for f in sorted(os.listdir(VISUAL)):
        if f.endswith(".html"):
            if os.path.exists(f"{OUT}/{f}"):
                sys.exit(f"site.py: docs/visual/{f} has the name of a page built from an org file")
            shutil.copyfile(f"{VISUAL}/{f}", f"{OUT}/{f}")
            v += 1
    n = 0
    for f in sorted(os.listdir(SPEC_PAGES)):
        if (f.endswith(".html") and not f.endswith(".template.html")) or f.endswith(".data.js"):
            shutil.copyfile(f"{SPEC_PAGES}/{f}", f"{OUT}/specs/{f}")
            n += 1
    open(f"{OUT}/.nojekyll", "w").close()
    print(f"site: {len(PAGES)} page(s), {v} visual page(s), {n} spec page file(s) -> {OUT}")
    if not n:
        print("site: no spec pages found; run orchestrate/docs/pages/build.py first", file=sys.stderr)


if __name__ == "__main__":
    build()
