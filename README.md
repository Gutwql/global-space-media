# Global Space Media

Public media repository for the Global Space Intelligence publishing workflow.

## Layout

- `images/YYYY-MM-DD-zh.jpg` — Chinese 9:16 editorial image
- `images/YYYY-MM-DD-en.jpg` — English 9:16 editorial image
- `reports/YYYY-MM-DD.md` — source-checked daily intelligence brief

## Publishing rules

- Store only original, approved JPEG deliverables.
- Keep Chinese and English images as separate files; do not combine languages in one image.
- Verify each uploaded file is publicly retrievable and served as an image before passing its raw URL to Metricool.
- Never treat a GitHub preview URL, local path, or temporary URL as a verified media URL.
- A post may be scheduled only after both image URLs and the Metricool post configuration have been validated.

## Public image URL pattern

`https://raw.githubusercontent.com/Gutwql/global-space-media/main/images/YYYY-MM-DD-zh.jpg`

Replace the date and language suffix with the actual committed file path.
