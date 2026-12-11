import Link from "next/link";

import { Logo } from "@/components/logo";

/**
 * Shell for the signed-out screens.
 *
 * Two panels on desktop: a flat navy panel that says what the product does, and the form.
 * On a phone the panel collapses to the logo so the form stays above the fold. No eyebrow,
 * no gradient, no decorative rings (Unvibe rules 2 and 8).
 */
export default function AuthLayout({ children }: LayoutProps<"/">) {
  return (
    <div className="min-h-dvh lg:grid lg:grid-cols-[1.1fr_1fr]">
      <aside className="field-navy surface-grain relative hidden flex-col justify-between gap-10 overflow-hidden px-12 py-10 text-white lg:flex xl:px-14 xl:py-12">
        <Link
          href="/"
          className="relative w-fit rounded-lg transition-opacity duration-150 hover:opacity-85 active:opacity-70"
        >
          <Logo />
        </Link>

        <div className="relative max-w-md">
          <h1 className="font-display text-4xl">Walk into your defense knowing your own work.</h1>
          <p className="mt-5 text-lg text-white/80">
            Upload your chapters. Academia Scribes keeps them in a private knowledge base
            only you can reach, then asks you what your panel will ask and marks your
            answers against what you actually wrote.
          </p>
        </div>

        <p className="text-sm text-white/70">Built for final-year students in Nigeria.</p>
      </aside>

      <main className="relative flex min-h-dvh flex-col justify-start px-6 py-8 sm:px-10 sm:py-12 lg:justify-center">
        <Link href="/" className="relative mb-6 w-fit text-brand sm:mb-10 lg:hidden">
          <Logo />
        </Link>
        {/*
          max-w-md, not max-w-sm: at text-4xl a 384px column wraps a headline like "Continue
          where your prep left off." into three ragged lines instead of two balanced ones.
        */}
        <div className="relative mx-auto w-full max-w-md">{children}</div>
      </main>
    </div>
  );
}
