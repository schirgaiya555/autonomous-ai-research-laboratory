"use client";

import { useEffect, useState } from 'react';

export default function Home() {
  const [backendStatus, setBackendStatus] = useState('checking');

  useEffect(() => {
    fetch('http://localhost:8000/health')
      .then((response) => response.json())
      .then((data) => setBackendStatus(data.status || 'unknown'))
      .catch(() => setBackendStatus('unavailable'));
  }, []);

  return (
    <main style={{ padding: 32, fontFamily: 'system-ui, sans-serif' }}>
      <h1>Autonomous AI Research Laboratory</h1>
      <p>Welcome to the Next.js frontend scaffold for the Codex-built project.</p>
      <p>
        Backend status: <strong>{backendStatus}</strong>
      </p>
      <ul>
        <li>
          <a href="http://localhost:8000">Backend Home</a>
        </li>
        <li>
          <a href="http://localhost:8000/api-docs">Backend API Docs</a>
        </li>
        <li>
          <a href="http://localhost:8000/docs">Project Docs</a>
        </li>
      </ul>
    </main>
  );
}
