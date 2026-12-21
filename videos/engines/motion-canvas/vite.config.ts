import { defineConfig } from "vite";
import mcPlugin from "@motion-canvas/vite-plugin";
import ffPlugin from "@motion-canvas/ffmpeg";
// the plugins ship as CommonJS: unwrap their default export
const motionCanvas: any = (mcPlugin as any).default ?? mcPlugin;
const ffmpeg: any = (ffPlugin as any).default ?? ffPlugin;
// keep the Next.js app's PostCSS config (repo root) out of this project
export default defineConfig({ plugins: [motionCanvas(), ffmpeg()], css: { postcss: { plugins: [] } } });
