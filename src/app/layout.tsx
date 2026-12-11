import type { Metadata, Viewport } from "next";
import { Atkinson_Hyperlegible_Next, Newsreader } from "next/font/google";
import { SITE_DESCRIPTION, SITE_NAME, SITE_URL } from "@/lib/site";
import "./globals.css";

/**
 * Typefaces, chosen for the subject (Unvibe rule 6 - never the default faces).
 *
 * Newsreader for headings: a serif made for long reading, so a heading reads like the title
 * page of a thesis. Atkinson Hyperlegible Next for body: drawn by the Braille Institute so
 * similar letters cannot be confused, which matters for a student reading a cited answer on
 * a small phone at 2am. The logo keeps its own face; see Brand_Assest/palette.md.
 *
 * next/font self-hosts both at build time with font-display: swap, and preloads them, so
 * there is no request to Google at runtime and no layout jump while they load.
 */
const display = Newsreader({
  subsets: ["latin"],
  variable: "--font-display-face",
  display: "swap",
  style: ["normal", "italic"],
  axes: ["opsz"],
});

const body = Atkinson_Hyperlegible_Next({
  subsets: ["latin"],
  variable: "--font-body-face",
  display: "swap",
});

export const metadata: Metadata = {
  metadataBase: new URL(SITE_URL),
  title: {
    default: `${SITE_NAME} - Defense Coach`,
    template: `%s | ${SITE_NAME}`,
  },
  description: SITE_DESCRIPTION,
  applicationName: SITE_NAME,
  // The social card itself is app/opengraph-image.tsx; Next wires its URL in here.
  openGraph: {
    type: "website",
    siteName: SITE_NAME,
    title: `${SITE_NAME} - Defense Coach`,
    description: SITE_DESCRIPTION,
    url: "/",
    locale: "en_NG",
  },
  twitter: {
    card: "summary_large_image",
    title: `${SITE_NAME} - Defense Coach`,
    description: SITE_DESCRIPTION,
  },
  // Students share links over WhatsApp and SMS; a bare number in a project title must not
  // turn into a "call" link on iOS.
  formatDetection: { telephone: false },
};

// Tints the phone's status bar and browser chrome to the page, so the app does not sit under
// a white strip on a dark canvas. Follows the system theme; these match --color-parchment.
export const viewport: Viewport = {
  width: "device-width",
  initialScale: 1,
  // Lets content draw under the notch and home indicator; padding uses safe-area insets.
  viewportFit: "cover",
  themeColor: [
    { media: "(prefers-color-scheme: light)", color: "#f6f8fb" },
    { media: "(prefers-color-scheme: dark)", color: "#0a1120" },
  ],
};

// Runs before paint, before React hydrates, so a returning student's chosen theme never
// flashes light-then-dark. Reads only the theme key it wrote itself and writes only a data
// attribute, and it is a fixed string with no interpolated data, so there is nothing here for
// an attacker to inject. If no explicit choice was ever saved, it stamps nothing at all and
// prefers-color-scheme in globals.css decides - the same "system" default described there.
const THEME_INIT_SCRIPT = `
  try {
    var t = localStorage.getItem("academia-scribes-theme");
    if (t === "light" || t === "dark") {
      document.documentElement.setAttribute("data-theme", t);
    }
  } catch (e) {}
`;

export default function RootLayout({ children }: LayoutProps<"/">) {
  return (
    <html lang="en" className={`${display.variable} ${body.variable}`} suppressHydrationWarning>
      {/*
        The theme script sits at the top of <body>, not in <head>. Netlify injects a
        promotional HTML comment into the <head> of every production page; React then found
        that comment where it expected this script, failed hydration (error #418) and
        re-rendered every page from scratch on the client. Nothing of ours in <head> means
        nothing for that comment to collide with. A blocking inline script at the start of
        <body> still runs before any content is parsed, so there is still no theme flash.
      */}
      <body>
        <script dangerouslySetInnerHTML={{ __html: THEME_INIT_SCRIPT }} />
        {children}
      </body>
    </html>
  );
}
