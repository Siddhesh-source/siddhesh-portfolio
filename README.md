# Siddhesh Chaudhari

My portfolio: full stack products, AI and the high-performance systems that run them.

**[See it live](https://siddhesh-dev30.vercel.app)**

![Assay, one of the featured projects](images/assay-overview.webp)

One page, plain HTML, CSS and JavaScript. No framework and no dependencies, so it opens fast and works anywhere.

- **Featured projects** slide over each other as you scroll.
- **Every project opens in place** with the problem, how it works, results and links. Each has its own address, such as `#project-assay`.
- **Filters** show the full stack, AI or systems work in one click.
- **The résumé** opens on the page and can be downloaded.
- **Dark by default**, with a light theme, keyboard control and reduced motion support.

## Run it

Open `index.html` in a browser. That is all.

## Change it

| To change | Edit |
|---|---|
| Projects | `build/projects.py` |
| Experience, tech stack, contact and page text | `build/build.py` |
| Résumé | Replace `resume.pdf` |
| Look and spacing | `styles.css` |

After editing anything in `build/`, run `python build/build.py` to write the pages again. It needs only Python 3.

## Deploy

Every push to `main` goes live on Vercel, and GitHub Actions checks the pages.

## Credits

Technology icons come from [skill-icons](https://github.com/tandpfun/skill-icons) and [Simple Icons](https://simpleicons.org); see `icons/LICENSE`. The typeface is Hanken Grotesk, under the SIL Open Font License.
