const BREVO_FORM_ACTION = 'https://2a1fb247.sibforms.com/serve/MUIFAGkJe4oLNt1pk848WoRGu5xI05BpDiWX1DPuNkVgOVvSEKxOqRgl6VtvDZyG4cIltSteYCSvxjcs6tT6RBkuI5B7G-8gzOOrbSJU6PVdqCuLlkeXzgPS1dBikYkRZj_4vCLNwLJnwCXiveTJQbg3IGGhriG54OclSktcyblQozqrkml2GYsPffFySt9tHtvFxkiAWEVEj5Mmkg==';

export function DownloadSignupForm() {
  return (
    <form action={BREVO_FORM_ACTION} method="POST" className="mt-5 space-y-4 border border-rule bg-white p-4 sm:p-5">
      <label htmlFor="EMAIL" className="field-label">
        Email address
        <input id="EMAIL" name="EMAIL" type="email" autoComplete="email" placeholder="name@example.com" required />
      </label>
      <button type="submit" className="button-primary w-full px-4 py-3 text-sm font-bold">
        Request the PDF by email
      </button>
      <p className="text-xs leading-relaxed text-ink/65">
        Submitting sends this address to Brevo for processing. The form provider manages its confirmation and delivery flow; see the Privacy Policy for details.
      </p>
    </form>
  );
}
