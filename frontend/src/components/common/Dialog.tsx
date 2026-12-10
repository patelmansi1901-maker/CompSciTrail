import { useEffect, useRef, type ReactNode } from "react";

type Props = { open: boolean; title: string; onClose: () => void; children: ReactNode };

export function Dialog({ open, title, onClose, children }: Props) {
  const ref = useRef<HTMLDialogElement>(null);
  useEffect(() => {
    const dialog = ref.current;
    if (!dialog) return;
    if (open && !dialog.open) dialog.showModal();
    if (!open && dialog.open) dialog.close();
  }, [open]);
  return <dialog ref={ref} aria-label={title} onClose={onClose} onCancel={onClose}>
    <div className="dialog__header"><h2>{title}</h2><button type="button" aria-label="Close dialog" onClick={onClose}>×</button></div>
    {children}
  </dialog>;
}
