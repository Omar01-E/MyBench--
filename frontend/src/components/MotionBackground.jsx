// src/components/MotionBackground.jsx
// OmarBench — by Omar
import { motion } from "framer-motion";
import React, { useRef } from "react";

export default function MotionBackground() {
  const ref = useRef(null);

  const blobs = [
    {
      size: 320,
      x: -200,
      y: -200,
      animate: { x: [100, 220, 100], y: [100, 200, 100] },
      color: "rgba(168, 85, 247, 0.35)",   // purple-500
    },
    {
      size: 380,
      x: 400,
      y: 120,
      animate: { x: [400, 180, 350], y: [120, 350, 200] },
      color: "rgba(139, 92, 246, 0.28)",   // violet-500
    },
    {
      size: 260,
      x: -80,
      y: 300,
      animate: { x: [-80, -120, 80], y: [300, 320, 400] },
      color: "rgba(217, 70, 239, 0.22)",   // fuchsia-600
    },
    {
      size: 210,
      x: 300,
      y: -80,
      animate: { x: [300, 320, 250], y: [-80, -120, 40] },
      color: "rgba(192, 132, 252, 0.30)",  // purple-400
    },
  ];

  return (
    <div
      className="absolute inset-0 pointer-events-none select-none overflow-hidden z-0"
      aria-hidden="true"
      ref={ref}
      style={{ willChange: "transform" }}
    >
      {/* Watermark */}
      <div
        className="absolute inset-0 flex items-center justify-center pointer-events-none select-none"
        style={{ zIndex: 1 }}
      >
        <span
          style={{
            fontSize: "18vw",
            fontWeight: 900,
            fontFamily: "Space Grotesk, sans-serif",
            color: "rgba(168, 85, 247, 0.04)",
            letterSpacing: "0.15em",
            userSelect: "none",
            whiteSpace: "nowrap",
          }}
        >
          OMAR
        </span>
      </div>

      {/* Gradient overlay */}
      <div className="absolute inset-0 bg-gradient-to-br from-white/90 via-white/70 to-white/50" />
      {/* Radial glow */}
      <div className="absolute inset-0 bg-[radial-gradient(circle_at_center,rgba(168,85,247,0.07),transparent_70%)]" />

      {/* Animated blobs */}
      {blobs.map((blob, i) => (
        <motion.div
          key={i}
          className="absolute rounded-full mix-blend-lighten"
          style={{
            width: blob.size,
            height: blob.size,
            left: blob.x,
            top: blob.y,
            background: blob.color,
            filter: "blur(72px)",
          }}
          animate={blob.animate}
          transition={{
            duration: 16 + i * 2,
            repeat: Infinity,
            repeatType: "mirror",
            ease: "easeInOut",
          }}
        />
      ))}
    </div>
  );
}
