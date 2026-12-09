import React from "react";
import {AbsoluteFill, interpolate, useCurrentFrame, useVideoConfig} from "remotion";

export const RikypeeDemo: React.FC = () => {
  const frame = useCurrentFrame();
  const {fps, width, height} = useVideoConfig();
  const progress = interpolate(frame, [0, fps * 2], [0, 1], {extrapolateRight: "clamp"});
  const drift = Math.sin(frame / 18) * Math.min(width, height) * 0.018;
  const titleOpacity = interpolate(frame, [8, 32], [0, 1], {extrapolateRight: "clamp"});
  const titleY = interpolate(frame, [8, 32], [48, 0], {extrapolateRight: "clamp"});
  const accentScale = 0.7 + progress * 0.45 + Math.sin(frame / 10) * 0.025;

  return (
    <AbsoluteFill style={{
      background: "linear-gradient(135deg, #080d1b 0%, #101d3b 52%, #07111e 100%)",
      color: "#f4f8ff",
      fontFamily: "Arial, Helvetica, sans-serif",
      overflow: "hidden",
    }}>
      <div style={{
        position: "absolute", width: height * 0.7, height: height * 0.7,
        borderRadius: "50%", right: width * 0.08, top: height * 0.12,
        background: "radial-gradient(circle, rgba(27,153,255,0.42), rgba(27,153,255,0.02) 68%, transparent 72%)",
        transform: `translateY(${drift}px) scale(${accentScale})`,
      }} />
      <div style={{
        position: "absolute", left: width * 0.11, top: height * 0.31,
        width: width * 0.42, height: 5, borderRadius: 5,
        background: "linear-gradient(90deg, #42d7ff, rgba(66,215,255,0))",
        transform: `scaleX(${progress})`, transformOrigin: "left",
      }} />
      <div style={{
        position: "absolute", left: width * 0.11, top: height * 0.38,
        opacity: titleOpacity, transform: `translateY(${titleY}px)`,
      }}>
        <div style={{fontSize: Math.round(height * 0.105), fontWeight: 800, letterSpacing: 5}}>
          RIKYPEE
        </div>
        <div style={{fontSize: Math.round(height * 0.033), marginTop: 18, color: "#7edfff", letterSpacing: 8}}>
          ANIMATION STUDIO
        </div>
        <div style={{fontSize: Math.round(height * 0.022), marginTop: 42, color: "#b8c7e6"}}>
          MULTI-ENGINE PRODUCTION PIPELINE
        </div>
      </div>
      <div style={{
        position: "absolute", left: width * 0.11, bottom: height * 0.11,
        fontSize: Math.round(height * 0.018), letterSpacing: 4, color: "rgba(220,235,255,0.55)",
      }}>
        BLENDER  /  REMOTION  /  FFMPEG
      </div>
    </AbsoluteFill>
  );
};
