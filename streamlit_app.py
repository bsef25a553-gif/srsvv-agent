import streamlit as st
from agent import review_srs, to_markdown
from extract import extract_text

st.set_page_config(page_title="SRS V&V Agent", layout="wide")
st.title("SRS Validation & Verification Agent")

text = st.text_area("Paste SRS text", height=250)
uploaded = st.file_uploader("...or upload a file", type=["md", "txt", "pdf", "docx"])

if st.button("Review SRS", type="primary"):
    try:
        src = extract_text(uploaded.name, uploaded.read()) if uploaded else text
    except ValueError as e:
        st.error(str(e))
        st.stop()
    with st.spinner("Reviewing... (30-90 sec)"):
        r = review_srs(src)
    if "error" in r:
        st.error(r["error"])
        st.stop()

    res = r["result"]
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Score", f"{res['score']}/100")
    c2.metric("Critical", res["counts"]["Critical"])
    c3.metric("Major", res["counts"]["Major"])
    c4.metric("Minor", res["counts"]["Minor"])
    st.subheader(res["status"])
    st.write(r.get("summary", ""))

    st.header("Findings")
    for f in r["findings"]:
        with st.expander(f"{f['id']} [{f['severity']}] {f['category']} - {f['location']}"):
            st.markdown(f"**Requirement:** {f['requirement_text']}")
            st.markdown(f"**Issue:** {f['issue']}")
            st.markdown(f"**Fix:** {f['recommended_fix']}")
            if f.get("rewritten_requirement"):
                st.markdown(f"**Rewrite:** {f['rewritten_requirement']}")

    st.header("Traceability Matrix")
    st.dataframe(r.get("traceability_matrix", []), use_container_width=True)

    st.header("Missing Items")
    for m in r.get("missing_items", []):
        st.markdown(f"- **{m.get('area')}:** {m.get('description')}")

    st.download_button("Download report (.md)", to_markdown(r), file_name="srs_report.md")