import { login, type AuthSession, type LoginCredentials } from "./auth";

/** Small UI-facing login helper; callers decide where to keep session data. */
export async function submitLogin(credentials: LoginCredentials, onSuccess: (session: AuthSession) => void): Promise<void> {
  const session = await login(credentials);
  onSuccess(session);
}
