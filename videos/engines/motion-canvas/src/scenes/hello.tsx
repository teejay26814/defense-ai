import { makeScene2D, Txt, Rect } from "@motion-canvas/2d";
import { createRef, all } from "@motion-canvas/core";
export default makeScene2D(function* (view) {
  const box = createRef<Rect>();
  const label = createRef<Txt>();
  view.fill("#0f1b3d");
  view.add(<Rect ref={box} width={0} height={160} radius={24} fill="#ffd166"><Txt ref={label} text="Motion Canvas works" fontSize={64} fontWeight={800} fill="#10131f" opacity={0} /></Rect>);
  yield* all(box().width(900, 0.6), label().opacity(1, 0.6));
  yield* box().rotation(4, 0.3).to(0, 0.3);
});
