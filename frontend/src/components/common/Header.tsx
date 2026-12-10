import type { ReactNode } from "react";

type Props = { children?: ReactNode };

export function Header({ children }: Props) {
  return <header className="site-header"><a className="site-header__brand" href="/">CompSciTrail</a><nav aria-label="Main navigation">{children}</nav></header>;
}
