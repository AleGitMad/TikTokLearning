import React, { useEffect, useRef } from 'react';
import { DotLottie } from '@lottiefiles/dotlottie-web';

const ShuttleAnimation = ({ onComplete }) => {
  const canvasRef = useRef(null);

  useEffect(() => {
    if (!canvasRef.current) return;

    const animation = new DotLottie({
      autoplay: true,
      loop: false, // niente loop
      canvas: canvasRef.current,
      //src: 'https://lottie.host/74638a72-9758-4c20-9d75-638206cfcb23/E1ZRtamUKe.lottie',
      src: 'https://lottie.host/a3683617-d660-4851-b5e0-0dd998608961/9xVklVwskB.lottie',
    });

    // Evento: animazione completata
    animation.addEventListener('complete', () => {
      if (onComplete) onComplete(); // chiama la callback
    });

    return () => animation.destroy();
  }, [onComplete]);

  return (
    <canvas
      ref={canvasRef}
      width={300}
      height={300}
      style={{
        width: '300px',
        height: '300px',
        position: 'absolute',
        top: '50%',
        left: '50%',
        transform: 'translate(-50%, -50%)',
        zIndex: 9999,
        pointerEvents: 'none',
      }}
    />
  );
};

export default ShuttleAnimation;
