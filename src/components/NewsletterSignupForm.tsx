'use client';

import { useState, type FormEvent } from 'react';

export function NewsletterSignupForm() {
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
        setMessage(data.error || 'Could not subscribe right now. Please try again.');
        return;
      }

      setStatus('success');
      setEmail('');
      setMessage('You are in. Check your inbox for the cheat sheet.');
    } catch {
      setStatus('error');
      setMessage('Network error. Please try again.');
    }
  }

  return (
    <form onSubmit={handleSubmit} className="mt-5 max-w-lg space-y-2">
      <div className="flex flex-col gap-3 sm:flex-row">
        <label className="sr-only" htmlFor="newsletter-email">
          Email address
        </label>
        <input
          id="newsletter-email"
          name="email"
          type="email"
          autoComplete="email"
          required
          disabled={status === 'submitting' || status === 'success'}
          value={email}
          onChange={(e) => setEmail(e.target.value)}
          placeholder="name@example.com"
          className="min-h-11 flex-1 border border-rule bg-white px-3 py-2 text-sm disabled:opacity-60"
        />
        <button
          type="submit"
          disabled={status === 'submitting' || status === 'success'}
          className="button-primary min-h-11 px-5 py-2.5 text-sm font-bold disabled:opacity-60"
        >
          {status === 'submitting' ? 'Sending...' : status === 'success' ? 'Sent' : 'Send it over'}
        </button>
      </div>

      {message ? (
        <p
          role="status"
          className={`text-xs font-medium ${status === 'error' ? 'text-red-700' : 'text-ink/80'}`}
        >
          {message}
        </p>
      ) : (
        <p className="sr-only">
          Submitting adds this email address to our list for the cheat sheet and occasional updates.
        </p>
      )}
    </form>
  );
}
