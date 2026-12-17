/**
 * Build a URL for a static file served alongside the app.
 *
 * The site is deployed to a project subpath (`/AeroGuard/`), which Vite exposes
 * as BASE_URL. Vite does NOT rewrite plain `href` strings in JSX, so a literal
 * `/docs/x.md` resolves against the domain root and 404s on GitHub Pages.
 * Always route static links through here.
 *
 * @param path Path relative to the site root, with no leading slash.
 */
export function assetUrl(path: string): string {
  return `${import.meta.env.BASE_URL}${path.replace(/^\/+/, "")}`;
}

/** The v2 preprint ships with the dashboard, including on GitHub Pages. */
export const PAPER_PDF = assetUrl("research/AeroGuard-2.0-Final.pdf");
export const PAPER_HTML = PAPER_PDF;
export const EVIDENCE = assetUrl("research/AeroGuard-2.0-Evidence.zip");

/** The internal, frozen end-to-end report the paper is synthesized from. */
export const FULL_REPORT = assetUrl("docs/AEROGUARD_FINAL_RESEARCH_REPORT.md");
export const PROVENANCE = assetUrl("docs/PROVENANCE.md");

/** Persistent public research record. */
export const DOI_URL = "https://doi.org/10.5281/zenodo.25314508";
export const GITHUB_URL = "https://github.com/hanusharan/AeroGuard";
export const EXPERIMENT_LOG = "https://github.com/hanusharan/AeroGuard/blob/main/experiments/EXPERIMENT_LOG.md";
