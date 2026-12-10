import type { ReactNode } from "react";

type Props = { children?: ReactNode };

export function Footer({ children }: Props) {
  return <footer className="site-footer">{children ?? <small>© {new Date().getFullYear()} CompSciTrail – Computing Science Toolkit</small>}</footer>;
}
