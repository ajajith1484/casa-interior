# Casa Interior in React

A React rebuild of the layout and motion of https://casainterior.framer.website/ (a commercial Framer template).
The code, wording and images here are original. The template's own text, photos and code are not included.

    npm install
    npm run dev      http://localhost:5202
    npm run build

- Wording, projects, contact details, image paths: `src/data/site.js` (all sample content)
- Images: `public/images`. Rendered with Blender by `artwork/scenes.py` (`pip install bpy`, then `python artwork/scenes.py public/images`)
- Contact form: set `formEndpoint` in `src/data/site.js`; until then it tells visitors nothing was sent
- Fonts: Almarai and Apfel Grotezk, both under the SIL Open Font License

Before publishing: confirm you hold a licence for the template design, and replace the "Casa Interior" name and sample content.
