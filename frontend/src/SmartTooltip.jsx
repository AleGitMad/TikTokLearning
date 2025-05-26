import React, { useRef, useLayoutEffect, useState } from "react";

const SmartTooltip = ({ children, className = "", ...props }) => {
  const tooltipRef = useRef(null);
  const [alignClass, setAlignClass] = useState(""); // "", "tooltip-left", "tooltip-right"

  useLayoutEffect(() => {
    if (!tooltipRef.current) return;

    const rect = tooltipRef.current.getBoundingClientRect();
    const padding = 8; // margine di sicurezza

    if (rect.left < padding) {
      setAlignClass("tooltip-left");
    } else if (rect.right > window.innerWidth - padding) {
      setAlignClass("tooltip-right");
    } else {
      setAlignClass("");
    }
  }, []);

  return (
    <div
      ref={tooltipRef}
      className={`custom-tooltip ${alignClass} ${className}`}
      {...props}
    >
      {children}
    </div>
  );
};

export default SmartTooltip;
