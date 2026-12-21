import React from "react";
import { Composition, AbsoluteFill, useCurrentFrame, interpolate } from "remotion";
const Hello: React.FC = () => {
  const f = useCurrentFrame();
  const y = interpolate(f, [0, 20], [40, 0], { extrapolateRight: "clamp" });
  return (
    <AbsoluteFill style={{ background: "#0f1b3d", justifyContent: "center", alignItems: "center" }}>
      <div style={{ color: "#ffd166", fontSize: 90, fontFamily: "Arial Black", transform: `translateY(${y}px)`, opacity: interpolate(f, [0, 20], [0, 1]) }}>
        Remotion works
      </div>
    </AbsoluteFill>
  );
};
export const Root: React.FC = () => <Composition id="Hello" component={Hello} durationInFrames={45} fps={30} width={1080} height={1920} />;
