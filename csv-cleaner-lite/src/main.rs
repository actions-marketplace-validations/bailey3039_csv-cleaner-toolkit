//! csv-cleaner-lite: trim cells, drop empty rows, dedupe rows.
//! Free lite tier: up to 50 data rows per run.
use std::collections::HashSet;
use std::env;
use std::fs;
use std::process::exit;

const FREE_ROW_LIMIT: usize = 50;

/// Minimal RFC4180-style CSV parser (quoted fields, embedded commas/newlines, "" escapes).
fn parse_csv(text: &str) -> Vec<Vec<String>> {
    let mut rows: Vec<Vec<String>> = Vec::new();
    let mut row: Vec<String> = Vec::new();
    let mut field = String::new();
    let mut in_quotes = false;
    let mut chars = text.chars().peekable();
    while let Some(c) = chars.next() {
        if in_quotes {
            if c == '"' {
                if chars.peek() == Some(&'"') {
                    chars.next();
                    field.push('"');
                } else {
                    in_quotes = false;
                }
            } else {
                field.push(c);
            }
        } else {
            match c {
                '"' if field.is_empty() => in_quotes = true,
                ',' => {
                    row.push(std::mem::take(&mut field));
                }
                '\r' => {}
                '\n' => {
                    row.push(std::mem::take(&mut field));
                    rows.push(std::mem::take(&mut row));
                }
                _ => field.push(c),
            }
        }
    }
    if !field.is_empty() || !row.is_empty() {
        row.push(field);
        rows.push(row);
    }
    rows
}

fn escape(field: &str) -> String {
    if field.contains(',') || field.contains('"') || field.contains('\n') {
        format!("\"{}\"", field.replace('"', "\"\""))
    } else {
        field.to_string()
    }
}

/// Returns (cleaned rows incl. header, empty_dropped, dupes_dropped, truncated).
fn clean(rows: Vec<Vec<String>>) -> (Vec<Vec<String>>, usize, usize, usize) {
    let mut out: Vec<Vec<String>> = Vec::new();
    let mut seen: HashSet<Vec<String>> = HashSet::new();
    let (mut empty, mut dupes, mut truncated) = (0usize, 0usize, 0usize);
    for (i, raw) in rows.into_iter().enumerate() {
        let row: Vec<String> = raw.iter().map(|c| c.trim().to_string()).collect();
        if i == 0 {
            out.push(row); // header always kept
            continue;
        }
        if row.iter().all(|c| c.is_empty()) {
            empty += 1;
            continue;
        }
        let key: Vec<String> = row.iter().map(|c| c.to_lowercase()).collect();
        if !seen.insert(key) {
            dupes += 1;
            continue;
        }
        if out.len() - 1 >= FREE_ROW_LIMIT {
            truncated += 1;
            continue;
        }
        out.push(row);
    }
    (out, empty, dupes, truncated)
}

fn main() {
    let args: Vec<String> = env::args().skip(1).collect();
    if args.is_empty() || args[0] == "-h" || args[0] == "--help" {
        eprintln!("Usage: csv-cleaner-lite <input.csv> [-o cleaned.csv]");
        eprintln!("Free lite tier: up to {} data rows. Full version ($19): https://payhip.com/b/QKy7D", FREE_ROW_LIMIT);
        eprintln!("Bundle ($39, CSV Cleaner + InvoiceSheet): https://bailey3039.gumroad.com/l/pfjeif?utm_source=crates&utm_campaign=bundle_cross_sell");
        exit(if args.is_empty() { 2 } else { 0 });
    }
    let input = &args[0];
    let mut output: Option<String> = None;
    let mut i = 1;
    while i < args.len() {
        if args[i] == "-o" && i + 1 < args.len() {
            output = Some(args[i + 1].clone());
            i += 2;
        } else {
            eprintln!("unknown argument: {}", args[i]);
            exit(2);
        }
    }
    let text = fs::read_to_string(input).unwrap_or_else(|e| {
        eprintln!("cannot read {}: {}", input, e);
        exit(1);
    });
    let text = text.strip_prefix('\u{feff}').unwrap_or(&text);
    let (rows, empty, dupes, truncated) = clean(parse_csv(text));
    let mut buf = String::new();
    for row in &rows {
        buf.push_str(&row.iter().map(|c| escape(c)).collect::<Vec<_>>().join(","));
        buf.push('\n');
    }
    match &output {
        Some(path) => {
            fs::write(path, &buf).unwrap_or_else(|e| {
                eprintln!("cannot write {}: {}", path, e);
                exit(1);
            });
            eprintln!("wrote {} ({} data rows, {} empty dropped, {} dupes dropped{})",
                path, rows.len().saturating_sub(1), empty, dupes,
                if truncated > 0 { format!(", {} rows over free {}-row limit truncated", truncated, FREE_ROW_LIMIT) } else { String::new() });
        }
        None => print!("{}", buf),
    }
    if truncated > 0 {
        eprintln!("note: {} rows over the free {}-row limit were truncated. Full version ($19, unlimited + batch + reports): https://payhip.com/b/QKy7D", truncated, FREE_ROW_LIMIT);
        eprintln!("Bundle deal: CSV Cleaner Toolkit ($19) + InvoiceSheet ($29) = $48 separately; get both for $39 (save $9): https://bailey3039.gumroad.com/l/pfjeif?utm_source=crates&utm_campaign=bundle_cross_sell");
    }
}

#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn trims_drops_empty_and_dupes() {
        let rows = parse_csv("name, email\n Alice , a@x.com \n,\nAlice,a@x.com\nBob,b@x.com\n");
        let (out, empty, dupes, truncated) = clean(rows);
        assert_eq!(out.len(), 3); // header + Alice + Bob
        assert_eq!(empty, 1);
        assert_eq!(dupes, 1);
        assert_eq!(truncated, 0);
        assert_eq!(out[1], vec!["Alice".to_string(), "a@x.com".to_string()]);
    }
    #[test]
    fn quoted_commas_survive() {
        let rows = parse_csv("a,b\n\"x,y\",2\n");
        let (out, _, _, _) = clean(rows);
        assert_eq!(out[1][0], "x,y");
        assert_eq!(escape(&out[1][0]), "\"x,y\"");
    }
    #[test]
    fn free_limit_is_50() {
        let mut s = String::from("n\n");
        for i in 0..60 { s.push_str(&format!("{}\n", i)); }
        let (out, _, _, truncated) = clean(parse_csv(&s));
        assert_eq!(out.len(), 51);
        assert_eq!(truncated, 10);
    }
}
