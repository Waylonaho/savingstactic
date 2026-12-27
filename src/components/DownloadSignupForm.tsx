'use client';

import { useState, type FormEvent } from 'react';

export function DownloadSignupForm() {
  const [email, setEmail] = useState('');
  const [status, setStatus] = useState<'idle' | 'submitting' | 'success' | 'error'>('idle');
  const [message, setMessage] = useState('');

  async function handleSubmit(e: FormEvent<HTMLFormElement>) {
    e.preventDefault();
    if (!email.trim()) return;

    setStatus('submitting');
    setMessage('');

    try {
      const res = await fetch('/api/subscribe', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ email: email.trim() }),
      });

      const data = await res.json().catch(() => ({}));

      if (!res.ok) {
        setStatus('error');
        setMessage(data.error || 'Could not process your request. Please try again.');
        return;
      }

      setStatus('success');
      setEmail('');
      setMessage('Request received. Check your inbox shortly for the PDF link.');
    } catch {
      setStatus('error');
      setMessage('Network error. Please try again.');
    }
  }

  return (
    <form onSubmit={handleSubmit} className="mt-5 space-y-4 border border-rule bg-white p-4 sm:p-5">
      <label htmlFor="download-email" className="field-label">
        Email address
        <input
          id="download-email"
          name="email"
          type="email"
          autoComplete="email"
          placeholder="name@example.com"
          required
          disabled={status === 'submitting' || status === 'success'}
          value={email}
          onChange={(e) => setEmail(e.target.value)}
        />
      </label>
      <button
        type="submit"
        disabled={status === 'submitting' || status === 'success'}
        className="button-primary w-full px-4 py-3 text-sm font-bold disabled:opacity-60"
      >
        {status === 'submitting'
          ? 'Sending request...'
          : status === 'success'
            ? 'Sent to your inbox'
            : 'Request the PDF by email'}
      </button>

      {message ? (
        <p
          role="status"
          className={`text-xs font-medium leading-relaxed ${
            status === 'error' ? 'text-red-700' : 'text-ink/80'
          }`}
        >
          {message}
        </p>
      ) : (
        <p className="text-xs leading-relaxed text-ink/65">
          We only use this address to send the PDF toolkit and occasional store-rule updates. See the Privacy Policy for details.
        </p>
      )}
    </form>
  );
}
