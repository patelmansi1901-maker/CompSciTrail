import type { ReactNode } from "react";

export type TableColumn<Row> = { key: keyof Row; header: string; render?: (value: Row[keyof Row], row: Row) => ReactNode };
type Props<Row> = { columns: TableColumn<Row>[]; rows: Row[]; rowKey: keyof Row; caption: string; emptyMessage?: string };

export function Table<Row extends Record<string, unknown>>({ columns, rows, rowKey, caption, emptyMessage = "No items to display." }: Props<Row>) {
  return <table className="data-table"><caption>{caption}</caption><thead><tr>{columns.map((column) => <th key={String(column.key)} scope="col">{column.header}</th>)}</tr></thead>
    <tbody>{rows.length ? rows.map((row) => <tr key={String(row[rowKey])}>{columns.map((column) => <td key={String(column.key)}>{column.render ? column.render(row[column.key], row) : String(row[column.key] ?? "")}</td>)}</tr>) : <tr><td colSpan={columns.length}>{emptyMessage}</td></tr>}</tbody>
  </table>;
}
