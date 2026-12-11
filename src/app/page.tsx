import Image from "next/image";
import Link from "next/link";
import type { Metadata } from "next";

import { buttonStyles } from "@/components/ui/button";
import { Logo } from "@/components/logo";
import { ThemeToggle } from "@/components/theme-toggle";
import { PLANS, PRICES_KOBO } from "@/lib/plans";

/**
 * The public landing page.
 *
 * Fully static: prerendered once at build and served from the CDN edge. A signed-in student
 * loses nothing - /login and /signup are signed-out-only routes in src/proxy.ts, so either
 * link sends them straight to their dashboard.
 *
 * Design (Unvibe, see CLAUDE.md): the one-line definition of quality is "a final-year
 * student on a cheap phone at 2am can see what this does to their own project, what it
 * costs, and how to start, in under a minute." Layout follows that, not a template: no
 * eyebrow labels, no icon-card grid, no decorative numbering, no gradient band. The one
 * creative highlight on the whole site is the examiner's pencil circle around "tomorrow".
 */
export const dynamic = "force-static";

export const metadata: Metadata = { alternates: { canonical: "/" } };

const naira = (kobo: number) =>
  new Intl.NumberFormat("en-NG", {
    style: "currency",
    currency: "NGN",
    maximumFractionDigits: 0,
  }).format(kobo / 100);

const { free, proposal, full } = PLANS;

/** Pricing rows, straight from the limits the app enforces. */
const ROWS: { label: string; free: string; proposal: string; full: string }[] = [
  { label: "Price", free: naira(0), proposal: naira(PRICES_KOBO.proposal), full: naira(PRICES_KOBO.full) },
  { label: "Access", free: "No time limit", proposal: `${proposal.days} days`, full: `${full.days} days` },
  {
    label: "Chapters read",
    free: "Chapter 1",
    proposal: `Chapters 1 to ${proposal.chapters}`,
    full: `All ${full.chapters} chapters`,
  },
  {
    label: "Questions to your project",
    free: String(free.answer),
    proposal: String(proposal.answer),
    full: String(full.answer),
  },
  {
    label: "Examiner question sets",
    free: String(free.questions),
    proposal: String(proposal.questions),
    full: String(full.questions),
  },
  {
    label: "Mock defenses",
    free: `${free.defense} of ${free.sittingLength} questions`,
    proposal: `${proposal.defense} of ${proposal.sittingLength} questions`,
    full: `${full.defense} of ${full.sittingLength} questions`,
  },
];

export default function Home() {
  return (
    <div className="min-h-dvh">
      <a
        href="#main"
        className="sr-only focus-visible:not-sr-only focus-visible:fixed focus-visible:left-4 focus-visible:top-4 focus-visible:z-50
          focus-visible:rounded-control focus-visible:bg-surface focus-visible:px-4 focus-visible:py-2 focus-visible:shadow-lifted"
      >
        Skip to content
      </a>

      <header className="mx-auto flex max-w-6xl items-center justify-between gap-4 px-gutter py-5">
        <Link
          href="/"
          aria-label="Academia Scribes home"
          className="rounded-control text-brand transition-opacity duration-150 hover:opacity-85 active:opacity-70"
        >
          <Logo markClassName="h-8 w-auto sm:h-9" />
        </Link>
        <nav aria-label="Main" className="flex items-center gap-1 sm:gap-2">
          <a
            href="#pricing"
            className="hidden min-h-11 items-center rounded-control px-3 text-sm font-medium text-ink
              transition-colors duration-150 hover:bg-navy-050 active:bg-navy-100 sm:inline-flex"
          >
            Pricing
          </a>
          <ThemeToggle className="text-ink-muted hover:bg-navy-050 hover:text-ink" />
          <Link
            href="/login"
            className="inline-flex min-h-11 items-center rounded-control px-3 text-sm font-medium text-ink
              transition-colors duration-150 hover:bg-navy-050 active:bg-navy-100"
          >
            Sign in
          </Link>
        </nav>
      </header>

      <main id="main">
        {/* Hero: the question, what it does, one action, and the real product beside it. */}
        <section className="mx-auto grid max-w-6xl items-center gap-12 px-gutter pb-16 pt-10 sm:pt-16 lg:grid-cols-[1.05fr_1fr] lg:gap-16 lg:pb-24">
          <div>
            <h1 className="max-w-[15ch] font-display text-5xl text-ink sm:text-6xl">
              If your defense was{" "}
              <span className="whitespace-nowrap">
                <PencilCircle>tomorrow</PencilCircle>,
              </span>{" "}
              would you be ready?
            </h1>

            <p className="measure mt-6 text-lg text-ink-muted sm:text-xl">
              Upload your final-year project. Academia Scribes reads your chapters, asks you
              what your panel will ask, marks your answers against your own work, and shows
              you which parts are still thin.
            </p>

            <div className="mt-8 flex flex-col gap-4 sm:flex-row sm:items-center">
              <Link href="/signup" className={buttonStyles({ size: "lg" })}>
                Upload your first chapter free
              </Link>
              <Link
                href="/login"
                className="inline-flex min-h-11 items-center justify-center rounded-control px-2 text-base font-medium text-brand
                  underline decoration-1 underline-offset-4 transition-colors duration-150 hover:decoration-2 active:opacity-70"
              >
                I already have an account
              </Link>
            </div>

            <p className="mt-5 text-sm text-ink-muted">
              The free plan reads Chapter 1 and gives you {free.answer} questions to your
              project and a {free.sittingLength}-question mock defense. No card.
            </p>
          </div>

          <figure className="mx-auto w-full max-w-xl lg:max-w-none">
            <div className="overflow-hidden rounded-feature bg-surface shadow-overlay">
              <Image
                src="/landing/ask-answer.webp"
                alt="Academia Scribes answering 'Why did I choose purposive sampling?' from a sample project, citing Chapter 3"
                width={1200}
                height={878}
                priority
                sizes="(min-width: 1024px) 560px, 100vw"
                className="h-auto w-full"
              />
            </div>
            <figcaption className="mt-3 text-sm text-ink-muted">
              A real answer from a sample project. It quotes the student&apos;s own
              Chapter 3 and warns them what the panel will ask next.
            </figcaption>
          </figure>
        </section>

        {/* What it does, grouped by what a student actually chooses between. */}
        <section aria-labelledby="what" className="bg-canvas">
          <div className="mx-auto max-w-6xl px-gutter py-section">
            <h2 id="what" className="max-w-[20ch] font-display text-4xl text-ink">
              Four ways to prepare, all built from your chapters.
            </h2>

            <div className="mt-12 grid gap-x-16 gap-y-12 lg:grid-cols-2">
              <dl className="space-y-10">
                <div>
                  <dt className="font-display text-2xl text-ink">Ask your project</dt>
                  <dd className="measure mt-2 text-ink-muted">
                    Ask anything in your own words. The answer comes from your chapters and
                    names the one it used, so you can check it before you say it in the
                    room.
                  </dd>
                </div>
                <div>
                  <dt className="font-display text-2xl text-ink">Drill the panel&apos;s questions</dt>
                  <dd className="measure mt-2 text-ink-muted">
                    Up to 20 examiner questions at a time, written from your project. Study
                    them as flashcards, or take them as a quiz where every wrong option
                    sounds like something you wrote.
                  </dd>
                </div>
                <div>
                  <dt className="font-display text-2xl text-ink">Remember your lists</dt>
                  <dd className="measure mt-2 text-ink-muted">
                    Your objectives, research questions and limitations, turned into a hook
                    you can recite in order. Built from your wording, not a template.
                  </dd>
                </div>
              </dl>

              <div>
                <h3 className="font-display text-2xl text-ink">Sit a mock defense</h3>
                <p className="measure mt-2 text-ink-muted">
                  {proposal.sittingLength} questions, asked the way a panel asks them. Each
                  answer is marked against your project, and the ones you were thin on come
                  back with what your chapters actually say.
                </p>
                <figure className="mt-6">
                  <div className="overflow-hidden rounded-surface bg-surface shadow-lifted">
                    <Image
                      src="/landing/readiness.webp"
                      alt="A mock defense result showing 94% readiness"
                      width={1200}
                      height={533}
                      sizes="(min-width: 1024px) 520px, 100vw"
                      className="h-auto w-full"
                    />
                  </div>
                  <figcaption className="mt-3 text-sm text-ink-muted">
                    The same sample student, second sitting: up from 72%.
                  </figcaption>
                </figure>
              </div>
            </div>
          </div>
        </section>

        {/* How it works: a real sequence, so it keeps its order. */}
        <section aria-labelledby="how" className="mx-auto max-w-6xl px-gutter py-section">
          <h2 id="how" className="font-display text-4xl text-ink">How it works</h2>
          <ol className="mt-8 max-w-3xl list-decimal space-y-4 pl-6 text-lg text-ink marker:font-display marker:text-ink-muted">
            <li>
              Upload your project as one PDF or Word file. It is split into chapters for you.
            </li>
            <li>
              Ask, drill and quiz yourself on it. Every question comes from your own work.
            </li>
            <li>
              Sit a mock defense. Your readiness score tells you when you are ready, and
              what to fix when you are not.
            </li>
          </ol>
        </section>

        {/* Pricing: a table, because people compare the plans line by line. */}
        <section aria-labelledby="pricing" className="bg-canvas">
          <div className="mx-auto max-w-6xl px-gutter py-section">
            <h2 id="pricing" className="font-display text-4xl text-ink">
              You defend once, so you pay once.
            </h2>
            <p className="measure mt-4 text-ink-muted">
              No subscription. Start free, then upgrade inside the app when your defense is
              about three weeks away. Payments go through Paystack; card details never reach
              this app.
            </p>

            <div className="mt-10 overflow-x-auto rounded-surface bg-surface shadow-raised">
              <table className="w-full min-w-[34rem] border-collapse text-left">
                <caption className="sr-only">What each plan includes</caption>
                <thead>
                  <tr className="border-b border-line">
                    <th scope="col" className="p-4 text-sm font-medium text-ink-muted sm:px-6">
                      <span className="sr-only">Plan detail</span>
                    </th>
                    <th scope="col" className="p-4 font-display text-xl font-semibold text-ink sm:px-6">
                      {free.label}
                    </th>
                    <th scope="col" className="p-4 font-display text-xl font-semibold text-ink sm:px-6">
                      Proposal
                    </th>
                    <th scope="col" className="p-4 font-display text-xl font-semibold text-ink sm:px-6">
                      Final defense
                    </th>
                  </tr>
                </thead>
                <tbody className="figures-data">
                  {ROWS.map((row) => (
                    <tr key={row.label} className="border-b border-line last:border-0">
                      <th scope="row" className="p-4 text-sm font-medium text-ink-muted sm:px-6">
                        {row.label}
                      </th>
                      <td className="p-4 text-ink sm:px-6">{row.free}</td>
                      <td className="p-4 text-ink sm:px-6">{row.proposal}</td>
                      <td className="p-4 text-ink sm:px-6">{row.full}</td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>

            <div className="mt-8">
              <Link href="/signup" className={buttonStyles({ size: "lg" })}>
                Start free
              </Link>
            </div>
          </div>
        </section>

        {/* Privacy, on the one flat navy field. */}
        <section className="field-navy surface-grain text-white">
          <div className="mx-auto max-w-6xl px-gutter py-section">
            <h2 className="max-w-[18ch] font-display text-4xl">Your project stays yours.</h2>
            <p className="measure mt-4 text-lg text-white/80">
              Each project is its own private knowledge base. Another student cannot reach
              your chapters, questions or answers, and that is enforced by the database,
              not just the app.
            </p>
          </div>
        </section>
      </main>

      <footer className="mx-auto flex max-w-6xl flex-wrap items-center justify-between gap-6 px-gutter py-10 text-sm text-ink-muted">
        <Logo className="text-brand" markClassName="h-6 w-auto" />
        <nav aria-label="Footer" className="flex flex-wrap gap-x-6 gap-y-2">
          <a href="#pricing" className="underline-offset-4 hover:text-ink hover:underline">Pricing</a>
          <Link href="/login" className="underline-offset-4 hover:text-ink hover:underline">Sign in</Link>
          <Link href="/signup" className="underline-offset-4 hover:text-ink hover:underline">Create an account</Link>
        </nav>
        <p>© {new Date().getFullYear()} Academia Scribes</p>
      </footer>
    </div>
  );
}

/**
 * The site's one creative highlight: the ring an examiner pencils around a word on a draft.
 * Hand-drawn, slightly open at the end, in the brand colour. Purely decorative, so the word
 * reads normally to a screen reader.
 */
function PencilCircle({ children }: { children: React.ReactNode }) {
  return (
    <span className="relative inline-block whitespace-nowrap">
      {children}
      <svg
        aria-hidden
        viewBox="0 0 300 100"
        preserveAspectRatio="none"
        className="pointer-events-none absolute -left-[9%] -top-[30%] h-[160%] w-[118%] overflow-visible text-brand"
      >
        <path
          d="M30 58 C 26 26, 120 10, 190 14 C 262 18, 292 36, 284 62 C 276 88, 190 96, 118 92 C 54 88, 14 78, 22 54 C 28 36, 70 26, 112 22"
          fill="none"
          stroke="currentColor"
          strokeWidth="3.2"
          strokeLinecap="round"
          vectorEffect="non-scaling-stroke"
        />
      </svg>
    </span>
  );
}
