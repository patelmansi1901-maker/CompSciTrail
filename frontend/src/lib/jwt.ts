/** Decode JWT claims for display and expiry checks. Never trust decoded claims for authorization. */
export function decodeJwtPayload<T extends Record<string, unknown> = Record<string, unknown>>(token: string): T | null {
  try {
    const part = token.split(".")[1];
    if (!part) return null;
    const base64 = part.replace(/-/g, "+").replace(/_/g, "/");
    const bytes = Uint8Array.from(atob(base64.padEnd(Math.ceil(base64.length / 4) * 4, "=")), (char) => char.charCodeAt(0));
    return JSON.parse(new TextDecoder().decode(bytes)) as T;
  } catch {
    return null;
  }
}

export function isJwtExpired(token: string, nowSeconds = Date.now() / 1000): boolean {
  const payload = decodeJwtPayload(token);
  return typeof payload?.exp !== "number" || payload.exp <= nowSeconds;
}
