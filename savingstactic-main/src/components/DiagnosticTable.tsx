type Props = { headers?: string[]; rows: string[][] };

export function DiagnosticTable({ headers = ['Symptom', 'Likely cause', 'Practical fix'], rows }: Props) {
  return (
    <div className="table-scroll" role="region" aria-label="Diagnostic table" tabIndex={0}>
      <table className="diagnostic-table min-w-[560px]">
        <thead><tr>{headers.map((header) => <th key={header} scope="col">{header}</th>)}</tr></thead>
        <tbody>{rows.map((row, rowIndex) => <tr key={`${rowIndex}-${row[0]}`}>{row.map((cell, cellIndex) => <td key={`${rowIndex}-${cellIndex}`}>{cell}</td>)}</tr>)}</tbody>
      </table>
    </div>
  );
}
