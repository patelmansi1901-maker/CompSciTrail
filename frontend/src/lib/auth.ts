import { apiRequest } from "./api";

export type LoginCredentials = { username: string; password: string };
export type AuthSession = { access: string; refresh?: string; user?: { id: string | number; username: string } };

/** Token storage policy is left to the app; prefer secure, HTTP-only cookies in production. */
export function login(credentials: LoginCredentials): Promise<AuthSession> {
  return apiRequest<AuthSession>("/auth/login/", { method: "POST", body: JSON.stringify(credentials) });
}

export function logout(): Promise<void> {
  return apiRequest<void>("/auth/logout/", { method: "POST" });
}
