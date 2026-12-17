import { Reveal } from "../ui/Reveal";
import { Pill } from "../ui/Primitives";
import { EVIDENCE, PAPER_HTML, PAPER_PDF, FULL_REPORT, PROVENANCE, DOI_URL, GITHUB_URL, EXPERIMENT_LOG } from "../../lib/links";

export function FinalCTA() {
  return (
    <section id="final" className="relative overflow-hidden border-t border-(--color-line) py-28 sm:py-36">
      <div className="grid-horizon pointer-events-none absolute inset-0 -z-10 opacity-60" />
      <div className="pointer-events-none absolute left-1/2 top-1/2 -z-10 h-[500px] w-[820px] -translate-x-1/2 -translate-y-1/2 rounded-full bg-(--color-signal)/[0.06] blur-[130px]" />

      <div className="mx-auto max-w-3xl px-6 text-center sm:px-8">
        <Reveal>
          <Pill tone="neutral">Simulation Research · v2.0</Pill>
        </Reveal>
        <Reveal delay={0.08}>
          <h2 className="mt-6 font-mono-tab text-4xl font-bold tracking-tight text-(--color-ink) sm:text-5xl">
            AeroGuard 2.0
          </h2>
        </Reveal>
        <Reveal delay={0.14}>
          <p className="mt-3 text-lg text-(--color-ink-soft)">Physics + AI + Aerospace</p>
        </Reveal>

        <Reveal delay={0.2}>
          <div className="mx-auto mt-12 max-w-xl rounded-2xl border border-(--color-signal)/25 bg-(--color-signal)/[0.05] p-6 sm:p-7">
            <span className="font-mono-tab text-[11px] font-medium uppercase tracking-[0.24em] text-(--color-signal)">
              The paper
            </span>
            <h3 className="mt-3 text-[17px] font-semibold leading-snug text-(--color-ink)">
              Evaluating Machine Learning for Early Aircraft Stall Prediction in Simulation

            </h3>
            <p className="mt-3 text-sm leading-relaxed text-(--color-ink-soft)">
              The 16-page preprint compares the forest with three physics-based forecasts,
              examines how changing the next command affects the outcome and measures warning
              time at matched false alarm rates.
            </p>
            <div className="mt-6 flex flex-wrap items-center justify-center gap-3">
              <a
                href={PAPER_HTML}
                target="_blank"
                rel="noreferrer"
                className="rounded-full bg-(--color-signal) px-6 py-3 font-mono-tab text-[12px] font-semibold uppercase tracking-[0.14em] text-(--color-void) transition-transform hover:scale-[1.03]"
              >
                Read the Research Paper
              </a>
              <a
                href={PAPER_PDF}
                download="AeroGuard-2.0-Final.pdf"

                className="rounded-full border border-(--color-signal)/40 px-6 py-3 font-mono-tab text-[12px] font-semibold uppercase tracking-[0.14em] text-(--color-signal) transition-colors hover:bg-(--color-signal)/10"
              >
                Download PDF
              </a>
            </div>
          </div>
        </Reveal>

        <Reveal delay={0.26}>
          <div className="mx-auto mt-7 max-w-xl rounded-2xl border border-(--color-line) bg-white/[0.025] p-6 text-left">
            <div className="flex flex-wrap items-center justify-between gap-3">
              <div>
                <div className="font-mono-tab text-[11px] uppercase tracking-[0.2em] text-(--color-signal)">Research record</div>
                <div className="mt-2 text-sm font-medium text-(--color-ink)">Persistent publication trail</div>
              </div>
              <span className="font-mono-tab text-[11px] text-(--color-ink-faint)">DOI 10.5281/zenodo.25314508</span>
            </div>
            <div className="mt-5 grid gap-3 sm:grid-cols-3">
              <a href={EVIDENCE} download="AeroGuard-2.0-Evidence.zip" className="rounded-xl border border-(--color-line-strong) px-4 py-3 font-mono-tab text-[11px] font-semibold uppercase tracking-[0.1em] text-(--color-ink) hover:border-(--color-signal)/50 hover:text-(--color-signal)">Evidence ZIP</a>
              <a href={GITHUB_URL} target="_blank" rel="noreferrer" className="rounded-xl border border-(--color-line-strong) px-4 py-3 font-mono-tab text-[11px] font-semibold uppercase tracking-[0.1em] text-(--color-ink) hover:border-(--color-signal)/50 hover:text-(--color-signal)">View GitHub</a>
              <a href={DOI_URL} target="_blank" rel="noreferrer" className="rounded-xl border border-(--color-line-strong) px-4 py-3 font-mono-tab text-[11px] font-semibold uppercase tracking-[0.1em] text-(--color-ink) hover:border-(--color-signal)/50 hover:text-(--color-signal)">DOI</a>
            </div>
            <div className="mt-3 text-center">
              <a href={EXPERIMENT_LOG} target="_blank" rel="noreferrer" className="font-mono-tab text-[10px] uppercase tracking-[0.12em] text-(--color-ink-faint) hover:text-(--color-signal)">Chronological experiment log →</a>
            </div>
          </div>
        </Reveal>

        <Reveal delay={0.30}>
          <div className="mt-7 flex flex-wrap items-center justify-center gap-4">
            <a
              href={FULL_REPORT}
              target="_blank"
              rel="noreferrer"
              className="rounded-full border border-(--color-line-strong) bg-white/[0.03] px-6 py-3 font-mono-tab text-[12px] font-semibold uppercase tracking-[0.14em] text-(--color-ink) transition-colors hover:border-(--color-signal)/50 hover:text-(--color-signal)"
            >
              Original research report
            </a>
            <a
              href={PROVENANCE}
              target="_blank"
              rel="noreferrer"
              className="rounded-full border border-(--color-line-strong) bg-white/[0.03] px-6 py-3 font-mono-tab text-[12px] font-semibold uppercase tracking-[0.14em] text-(--color-ink) transition-colors hover:border-(--color-signal)/50 hover:text-(--color-signal)"
            >
              Provenance
            </a>
            <a
              href="#results"
              className="rounded-full border border-(--color-line-strong) bg-white/[0.03] px-6 py-3 font-mono-tab text-[12px] font-semibold uppercase tracking-[0.14em] text-(--color-ink) transition-colors hover:border-(--color-signal)/50 hover:text-(--color-signal)"
            >
              Explore Results
            </a>
          </div>
        </Reveal>

        <Reveal delay={0.3}>
          <div className="mx-auto mt-14 max-w-xl space-y-3 font-mono-tab text-[11px] leading-relaxed text-(--color-ink-faint)">
            <p>
              AeroGuard is an experimental research platform evaluated in simulation. It has not
              been validated using real-aircraft flight data or flight tests and is not approved or
              intended for operational flight-safety decisions. Not peer-reviewed. Not a certified
              aviation safety tool.
            </p>
            <p>
              The simulator and replay illustrate the original model. The 2.0 first-crossing results,
              calibration analysis and matched-rate comparisons are documented in the preprint
              and accompanying evidence archive.

            </p>
            <p>
              Bulusu Hanu Sharan conceived AeroGuard, designed the original study and evaluated its results.
              Claude assisted with software and writing. ChatGPT assisted with follow-up experiments, analysis, figures and drafting.
              See the{" "}
              <a
                href="https://github.com/hanusharan/AeroGuard/blob/research/aeroguard-2-review-20261216/portfolio/Contributions.md"
                target="_blank"
                rel="noreferrer"
                className="underline decoration-(--color-line-strong) underline-offset-2 hover:text-(--color-signal)"
              >
                disclosure
              </a>
              .
            </p>
          </div>
        </Reveal>
      </div>
    </section>
  );
}
