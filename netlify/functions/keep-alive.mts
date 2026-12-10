import type { Config } from "@netlify/functions";
import { createClient } from "@supabase/supabase-js";

/**
 * Keeps the Supabase project from being paused.
 *
 * The free plan pauses a project after about a week with no activity. A paused database
 * does not fail fast: signed-in pages hang waiting on it, which is how the site looked
 * "very slow" twice before anyone noticed it was asleep.
 *
 * Once a day this runs one tiny read through the public API. It uses the anon key, so RLS
 * applies and the result is always empty - no student data is read. The point is only
 * that a real query reaches Postgres, which counts as activity.
 *
 * Remove this once the project is on a paid plan, which never pauses.
 */
export default async function handler(): Promise<Response> {
  const url = process.env.NEXT_PUBLIC_SUPABASE_URL;
  const anonKey = process.env.NEXT_PUBLIC_SUPABASE_ANON_KEY;
  if (!url || !anonKey) {
    console.error("[keep-alive] Supabase URL or anon key is not set");
    return new Response("not configured", { status: 500 });
  }

  const supabase = createClient(url, anonKey, { auth: { persistSession: false } });
  const started = Date.now();
  const { error } = await supabase.from("projects").select("id").limit(1);
  const ms = Date.now() - started;

  if (error) {
    console.error(`[keep-alive] query failed after ${ms}ms: ${error.message}`);
    return new Response("query failed", { status: 502 });
  }
  console.log(`[keep-alive] database answered in ${ms}ms`);
  return new Response("ok");
}

// 06:17 UTC daily: an off-minute, outside the busy top of the hour.
export const config: Config = { schedule: "17 6 * * *" };
