import React, { useState } from 'react';

function VMControl() {
  const [status, setStatus] = useState('stopped');

  const handleStart = () => setStatus('running');
  const handleStop = () => setStatus('stopped');

  return (
    <div>
      <h2>VM Control</h2>
      <p>Status: {status}</p>
      <button onClick={handleStart}>Start VM</button>
      <button onClick={handleStop}>Stop VM</button>
    </div>
  );
}

export default VMControl;