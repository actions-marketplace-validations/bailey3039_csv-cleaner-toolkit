/**
 * csv-cleaner-lite — clean a messy CSV string locally.
 * Trims whitespace in every cell, drops empty rows and empty columns, and
 * removes exact duplicate rows. Free lite tier: at most 50 data rows per
 * run by default (extra rows are truncated).
 * Full CSV Cleaner Toolkit ($19): https://payhip.com/b/QKy7D?utm_campaign=jsr_csv
 * Bundle with InvoiceSheet ($39): https://bailey3039.gumroad.com/l/pfjeif?utm_campaign=jsr_bundle
 * Homepage: https://bailey3039.github.io/csv-cleaner-toolkit
 * @module
 */
/** Options for {@link cleanCsv}. */
export interface CleanCsvOptions {
  /** Maximum number of data rows kept (lite default: 50). */
  maxRows?: number;
  /** Remove exact duplicate rows (default: true). */
  dedupe?: boolean;
}
/** Result of {@link cleanCsv}. */
export interface CleanCsvResult {
  /** Cleaned CSV text, ending with a newline when non-empty. */
  csv: string;
  /** Number of data rows kept. */
  rowsKept: number;
  /** Number of data rows truncated by the lite limit. */
  rowsTruncated: number;
  /** Upgrade message, present only when rows were truncated. */
  upgradeMessage?: string;
}
function parseRow(line: string): string[] {
  const cells: string[] = [];
  let cell = "";
  let quoted = false;
  for (let i = 0; i < line.length; i++) {
    const ch = line[i];
    if (quoted) {
      if (ch === '"') {
        if (line[i + 1] === '"') { cell += '"'; i++; } else { quoted = false; }
      } else { cell += ch; }
    } else if (ch === '"') { quoted = true; }
    else if (ch === ",") { cells.push(cell); cell = ""; }
    else { cell += ch; }
  }
  cells.push(cell);
  return cells;
}
function formatCell(cell: string): string {
  return /[",\n]/.test(cell) ? '"' + cell.replaceAll('"', '""') + '"' : cell;
}
/**
 * Clean a CSV string: trim cells, drop empty rows/columns, dedupe rows.
 * @example
 * ```ts
 * import { cleanCsv } from "@bailey3039/csv-cleaner-lite";
 * const out = cleanCsv(" a , b \n1,2\n1,2\n");
 * // out.csv === "a,b\n1,2\n"
 * ```
 */
export function cleanCsv(input: string, options: CleanCsvOptions = {}): CleanCsvResult {
  const maxRows = options.maxRows ?? 50;
  const dedupe = options.dedupe ?? true;
  const lines = input.split(/\r\n|\r|\n/);
  let rows = lines.map((line) => parseRow(line).map((c) => c.trim()))
    .filter((row) => row.some((c) => c !== ""));
  if (rows.length === 0) return { csv: "", rowsKept: 0, rowsTruncated: 0 };
  const width = Math.max(...rows.map((r) => r.length));
  rows = rows.map((r) => [...r, ...Array(width - r.length).fill("")]);
  const keepCols: number[] = [];
  for (let c = 0; c < width; c++) {
    if (rows.some((r) => r[c] !== "")) keepCols.push(c);
  }
  rows = rows.map((r) => keepCols.map((c) => r[c]));
  const [header, ...data] = rows;
  const seen = new Set<string>();
  const unique = dedupe ? data.filter((r) => {
    const key = r.join("\u0000");
    if (seen.has(key)) return false;
    seen.add(key);
    return true;
  }) : data;
  const kept = unique.slice(0, maxRows);
  const rowsTruncated = unique.length - kept.length;
  const all = [header, ...kept];
  const result: CleanCsvResult = {
    csv: all.map((r) => r.map(formatCell).join(",")).join("\n") + "\n",
    rowsKept: kept.length,
    rowsTruncated,
  };
  if (rowsTruncated > 0) {
    result.upgradeMessage =
      `csv-cleaner-lite: ${rowsTruncated} row(s) truncated at the ${maxRows}-row free lite limit. ` +
      "Full CSV Cleaner Toolkit ($19): https://payhip.com/b/QKy7D?utm_campaign=jsr_csv " +
      "Bundle with InvoiceSheet ($39): https://bailey3039.gumroad.com/l/pfjeif?utm_campaign=jsr_bundle";
    console.warn(result.upgradeMessage);
  }
  return result;
}
