const BREVO_FORM_ACTION = 'https://2a1fb247.sibforms.com/serve/MUIFAGkJe4oLNt1pk848WoRGu5xI05BpDiWX1DPuNkVgOVvSEKxOqRgl6VtvDZyG4cIltSteYCSvxjcs6tT6RBkuI5B7G-8gzOOrbSJU6PVdqCuLlkeXzgPS1dBikYkRZj_4vCLNwLJnwCXiveTJQbg3IGGhriG54OclSktcyblQozqrkml2GYsPffFySt9tHtvFxkiAWEVEj5Mmkg==';

export function NewsletterSignupForm() {
  return (
    <form action={BREVO_FORM_ACTION} method="POST" className="mt-5 flex max-w-lg flex-col gap-3 sm:flex-row">
      <label className="sr-only" htmlFor="EMAIL">Email address</label>
      <input id="EMAIL" name="EMAIL" type="email" autoComplete="email" required placeholder="name@example.com" className="min-h-10 flex-1 border border-rule bg-white px-3 py-2 text-sm" />
      <button type="submit" className="button-primary px-5 py-2.5 text-sm font-bold">Send it over</button>
      <p className="sr-only">Submitting sends this email address to Brevo. Occasional notes may include updates to store rules or deals.</p>
    </form>
  );
}
