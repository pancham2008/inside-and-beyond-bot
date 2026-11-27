import React from "react";
import { Composition } from "remotion";
import { ScienceShort, ScienceProps } from "./ScienceShort";

const defaultProps: ScienceProps = {
  durationSec: 40,
  climaxStartSec: 34,
  audioUrl: "mixed_audio.mp3",
  brandTag: "INSIDE & BEYOND",
  pillarLabel: "DEEP SCIENCE 3D",
  scenes: [{ img: "art/scene_1.jpg", start: 0, end: 40 }],
  captions: [{ text: "What happens at 11,000 meters?", start: 0, end: 3.0, isClimax: false }],
};

export const RemotionRoot: React.FC = () => {
  return (
    <Composition
      id="ScienceShort"
      component={ScienceShort}
      width={1080}
      height={1920}
      fps={30}
      durationInFrames={1200}
      defaultProps={defaultProps}
      calculateMetadata={({ props }) => ({
        durationInFrames: Math.max(300, Math.ceil((props.durationSec || 40) * 30)),
      })}
    />
  );
};
