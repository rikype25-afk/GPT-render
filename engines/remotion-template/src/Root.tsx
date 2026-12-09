import React from "react";
import {Composition} from "remotion";
import {RikypeeDemo} from "./RikypeeDemo";

export const Root: React.FC = () => {
  return (
    <Composition
      id="RikypeeDemo"
      component={RikypeeDemo}
      durationInFrames={180}
      fps={30}
      width={1920}
      height={1080}
    />
  );
};
