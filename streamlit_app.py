"""CSV Cleaner — free online demo (50 rows). Data is processed on Streamlit servers; use sample data."""
import csv, io
import streamlit as st

st.set_page_config(page_title="CSV Cleaner — Free Demo", page_icon="🧹")
st.title("🧹 CSV Cleaner — Free Online Demo")
st.write("Paste messy CSV below. Trims whitespace, removes duplicate and empty rows, "
         "and lowercases email columns. **Free demo: up to 50 rows.**")
st.warning("Privacy: this demo runs on Streamlit Community Cloud servers, so pasted data "
           "is processed server-side. Please use sample data, not sensitive data. "
           "The full toolkit runs 100% locally in your browser.")
sample = "name, email , city\n Alice , ALICE@Example.com , Berlin\nBob,bob@example.com,Paris\n Alice , ALICE@Example.com , Berlin\n\nCarol,carol@example.com , Rome\n"
text = st.text_area("Messy CSV", value=sample, height=180)
if st.button("Clean CSV"):
    rows = list(csv.DictReader(io.StringIO(text)))
    fields = [f.strip() for f in (rows[0].keys() if rows else [])]
    if len(rows) > 50:
        st.error(f"Free demo limit is 50 rows (you pasted {len(rows)}). "
                 "Get the full toolkit for unlimited rows: https://payhip.com/b/QKy7D")
    else:
        out, seen, dupes = [], set(), 0
        for r in rows:
            nr = {(k.strip() if k else k): (v.strip() if isinstance(v, str) else "") for k, v in r.items()}
            for k in nr:
                if k and "email" in k.lower():
                    nr[k] = nr[k].lower()
            if not any(nr.values()):
                continue
            key = tuple(v.lower() for v in nr.values())
            if key in seen:
                dupes += 1
                continue
            seen.add(key)
            out.append(nr)
        buf = io.StringIO()
        w = csv.DictWriter(buf, fieldnames=fields)
        w.writeheader()
        w.writerows(out)
        st.success(f"Cleaned: {len(rows)} rows in → {len(out)} rows out, {dupes} duplicates removed.")
        st.code(buf.getvalue(), language="csv")
        st.download_button("Download cleaned.csv", buf.getvalue(), "cleaned.csv", "text/csv")
st.markdown("---")
st.markdown("**[Get the full CSV Cleaner Toolkit — $19 one-time](https://payhip.com/b/QKy7D?utm_campaign=streamlit_csv)** "
            "(unlimited rows, runs locally) · "
            "[Free browser version](https://worriedly-milo-989.rehost.page/)")
st.markdown("**[Bundle: InvoiceSheet + CSV Cleaner Toolkit — $39 together](https://bailey3039.gumroad.com/l/pfjeif?utm_source=streamlit&utm_medium=demo&utm_campaign=bundle_cross_sell)** "
            "(separately $48, save $9)")
