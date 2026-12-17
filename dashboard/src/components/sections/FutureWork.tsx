import { Reveal } from "../ui/Reveal";
import { Section, SectionTitle, GlassPanel, SourceNote } from "../ui/Primitives";

// What the evidence on this page does not yet settle. Each item is a gap named
// in the repository's own reports, not a new claim.
const OPEN = [
  {
    title: "Independent replication",
    body: "An independent team could repeat the study from raw trajectories and test whether the conclusions hold.",
  },
  {
    title: "Prospective alarm rates",
    body: "The 2.0 matched-rate curves use test outcomes. A prospective experiment should fix alert thresholds before collecting new flights.",
  },
  {
    title: "Aircraft-specific lift data",
    body: "The paper compares the modeled lift curve with published NACA 2412 measurements. A two-dimensional airfoil cannot establish the stall angle of a whole aircraft.",
  },
  {
    title: "Real flight data",
    body: "The forecasts were evaluated in simulation. Independently labeled flight data would test transfer to real maneuvers.",
  },
  {
    title: "Expert and peer review",
    body: "Researchers provided informal feedback. The preprint has not undergone formal peer review.",
  },
];

export function FutureWork() {
  return (
    <Section id="future-work">
      <SectionTitle
        kicker="13 — Open Questions"
        title="What this work has not yet shown."
        lede="The questions below are where the evidence currently stops. They are stated so that nothing on this page is read as settling them."
      />
      <div className="grid gap-4 sm:grid-cols-2 [&>*]:min-w-0">
        {OPEN.map((o, i) => (
          <Reveal key={o.title} delay={i * 0.04}>
            <GlassPanel className="h-full p-6">
              <h3 className="text-[15px] font-semibold text-(--color-ink)">{o.title}</h3>
              <p className="mt-2 text-sm leading-relaxed text-(--color-ink-soft)">{o.body}</p>
            </GlassPanel>
          </Reveal>
        ))}
      </div>
      <SourceNote>
        outputs/phase4/run_20261015T152932Z/REPORT.md §9, §11; experiments/phase4/SIMULATOR_ASSUMPTIONS.md;
        REPRODUCIBILITY_REPORT.md (replication status).
      </SourceNote>
    </Section>
  );
}
