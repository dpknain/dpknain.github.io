# Deepak Nain's website: how to edit it

Everything you will ever want to change lives in **one file, `content.json`**, plus the photos in the **`media`** folder.
A small program (`build.py`) turns them into the finished page. GitHub runs it for you every time you save a change, so you never have to build anything yourself.

---

## One-time setup (about 20 minutes)

1. Create a free account on github.com and a new **public repository** (any name, for example `website`).
2. Upload everything in this folder to it: **Add file → Upload files**, drag in all the files and folders, then **Commit changes**.
   Check that the repository shows `.github/workflows/pages.yml`. If the `.github` folder is missing, choose **Add file → Create new file**, type `.github/workflows/pages.yml` as the name, paste in the text from the file of the same name in this folder, and commit.
3. In the repository open **Settings → Pages**. Under **Build and deployment → Source** choose **GitHub Actions**.
4. Open the **Actions** tab. The first run starts by itself and takes about two minutes. A green tick means the site is live.
5. Back in **Settings → Pages**, type your domain (`www.deepaknain.in`) under **Custom domain**, save, and tick **Enforce HTTPS** when it becomes available.
6. At your domain registrar add these DNS records: a `CNAME` for `www` pointing to `YOUR-GITHUB-USERNAME.github.io`, and four `A` records for the bare domain pointing to 185.199.108.153, 185.199.109.153, 185.199.110.153 and 185.199.111.153. Check these against GitHub's current "custom domain" help page.
7. Add the site to Google Search Console and submit `https://www.deepaknain.in/sitemap.xml`.

---

## Everyday editing

1. On GitHub open **`content.json`**, click the **pencil icon** (Edit), make your change, and click **Commit changes**.
2. Wait about two minutes. The **Actions** tab shows a green tick when the page is updated.
3. If you see a red cross, open it: the message says in plain English what is wrong (usually a missing comma). The old site stays online until you fix it.

**The four rules of the file**
- Text goes between double quotes: `"like this"`.
- Entries in a list are separated by a comma. There is **no comma after the last entry**.
- To make words a link, write `[the words to click](https://the-address)`, for example `[IISER Mohali](https://www.iisermohali.ac.in/)`. Links work in any text.
- For *italics* write `<i>Polistes wattii</i>`. As shortcuts, `{PW}` writes *Polistes wattii* and `{XG}` writes *Xenos gadagkari*.
- If you need a double quote inside a text, write `\"`.

---

## Copy-and-paste examples

Put new entries at the **top** of their list (newest first). Each example is one entry; remember the comma after it when something follows.

**A news item** (in `"news"`). The newest goes at the top. News shows as a slider: one item at a time, with arrows and dots. `link`, `link_label`, `image` and `image_alt` are all optional; an item with no picture simply fills the width. For a picture, put the file in `media/` and name it here. A file name starting with `paper-` is published without the watermark, which suits a journal page.

```json
{
 "date": "March 2027",
 "text": "Gave a talk at the <i>Polistes</i> meeting in Delhi.",
 "link": "https://example.org/meeting",
 "link_label": "Meeting website",
 "image": "paper-example.jpg",
 "image_alt": "First page of the paper"
},
```

**A new paper** (in `"publications"`). Write your own name as `Nain D`; it is made bold automatically. Add `*` for equal contribution. `"cover"` is optional: save the journal cover as `media/cover-NAME.jpg` and write NAME here; leave `""` for a plain journal tile.
```json
{
 "year": "2027",
 "authors": "Nain D, Rana A, Sen R",
 "title": "Title of the paper with {XG} in italics",
 "journal": "Journal Name",
 "volume": "12(3): 100–110",
 "doi": "10.1234/example.2027.001",
 "cover": ""
},
```

**A new talk or poster** (in `"talks"`). `"prize"` and the link are optional; use `""` to leave them empty.
```json
{
 "date": "Mar 2027",
 "title": "Title of the talk",
 "venue": "Conference name, City, Country",
 "prize": "Best Poster Award",
 "link": "https://conference-website.org/",
 "link_label": "Conference website"
},
```

**A new award or grant** (in `"awards"`), and its body if it is new (in `"funding"`):
```json
{ "year": "2027", "title": "Name of the award", "detail": "Where or why" },
```
```json
{
 "name": "SHORT NAME",
 "full": "Full name of the funding body, country.",
 "gave": "What it gave you and when.",
 "links": [ { "label": "website.org", "url": "https://website.org/" } ]
},
```

**A new research topic** (in `"threads"` under `"research"`). `"note"` and `"figure"` are optional.
```json
{
 "title": "Short title",
 "text": [ "First paragraph.", "Second paragraph if you want one." ],
 "note": "Published in <a href=\"https://doi.org/10.1234/x\">Journal, 2027</a>",
 "figure": { "file": "photo-name", "alt": "Describe the picture for screen readers", "caption": "Short caption" }
},
```

**More photos or videos** (in `"more_photos"`; they appear under "Field and lab" in rows of three):
```json
{ "file": "my-new-photo.jpg", "alt": "What the photo shows", "caption": "Caption" },
{ "type": "video", "file": "my-clip", "caption": "Caption" }
```
For a video, upload both `my-clip.mp4` and a still picture `my-clip-poster.jpg` to `media`.

**Other changes**
- The line about postdoc positions, the headline, your links: `"hero"` and `"links"`.
- "Last updated": `"updated"` under `"site"`. Change it when you edit.
- Your CV: upload a file named exactly **`cv.pdf`** to the main folder of the repository. A "CV (PDF)" button then appears.

---

## Photos and videos

- **Upload:** open the `media` folder on GitHub, then **Add file → Upload files**.
- **Size:** keep photos about 1,000–1,600 pixels wide and under 500 KB (the free site squoosh.app does this in a few clicks), and videos under about 4 MB. Big files make the page slow on phones.
- **Names:** use lower-case letters, digits and hyphens, and match the name in `content.json` exactly.
- Do not post photos of people without their permission, and check journals' rules before using their cover images.

---

## Protecting your photos and videos

No public web page can be made copy-proof: anyone can take a screenshot. These measures make copying harder and misuse easier to prove:

- **Watermark.** Every published photo and video gets a small "© Deepak Nain" in the bottom-right corner. It is added only to the published copies; your originals in `media/` stay clean. Journal covers are not marked because they belong to the publishers. To change the text or switch it off, edit `"protection"` in `content.json` (`"watermark": false`). The watermark is sized and placed so that it looks the same on every picture and is never cut off where the page crops a photo; that uses the `LOOK` table in `build.py`. A new photo you add is not in that table and simply uses the default, which suits most photos.
- **Rights notice.** The footer says the photographs and videos may not be reused without your written permission and has an "Ask for permission" email link. Change the wording under `"rights"` in `content.json`.
- **Harder to save.** Right-click and drag are blocked on photos and videos, and videos have no download button. Someone who knows how can still get around this.
- **Search engines and AI.** Google is asked not to list your images in image search, and `robots.txt` asks known AI-training crawlers to stay away. Well-behaved crawlers obey; others may not.
- **Low resolution.** Keep photos at web size (about 1,000–1,600 pixels wide). Never upload the full-resolution original.
- **If someone copies your work,** you can ask the website or platform to take it down, citing the notice on your page. Only claim photos you took yourself or have permission to claim.

---

## What is not in `content.json`

The *Parasite* and *Wasp* sections, the layout of the photo grids, and the design (colours, fonts) are in `build.py`. To change them, edit `build.py` in the same way, or open a chat with Claude, attach this folder, and describe what you want.

## Trying it on your own computer (optional)

Install Python 3 and, for the watermark, `pip install pillow` and ffmpeg. Then open a terminal in this folder and run `python3 build.py`, then open `dist/index.html` in a browser.
