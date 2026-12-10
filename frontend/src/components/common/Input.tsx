import type { InputHTMLAttributes } from "react";

type Props = InputHTMLAttributes<HTMLInputElement> & { label: string; error?: string };

export function Input({ label, id, error, ...props }: Props) {
  const inputId = id ?? props.name;
  return <label className="field" htmlFor={inputId}>
    <span className="field__label">{label}</span>
    <input id={inputId} aria-invalid={Boolean(error)} aria-describedby={error ? `${inputId}-error` : undefined} {...props} />
    {error && <span id={`${inputId}-error`} className="field__error" role="alert">{error}</span>}
  </label>;
}
