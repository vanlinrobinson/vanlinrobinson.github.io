# Vanlin Sathya, Ph.D. — academic website

Static site in the AcademicPages layout (left author sidebar, top menu, separate pages). No build step needed to host it:
push this folder to a GitHub repository and enable GitHub Pages, or open index.html locally.

Pages: index (about), publications (by year), research, teaching, experience, awards, talks (videos, talks, media), service, news.
Shared files: style.css, site.js, assets/ (photo and CV PDF).

Other folders: cv-source/ holds the LaTeX source of the CV (build with pdflatex; needs moderncv). tools/build_site.py is the script that generated these pages (it reads its data from local working folders, so edit the HTML directly for small changes).
