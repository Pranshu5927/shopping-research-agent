import streamlit as st

from services.research_service import run_research

st.set_page_config(
    page_title="Shopping Research Assistant",
    page_icon="🔍",
    layout="wide",
)

st.title("Shopping Research Assistant")
st.caption("AI-powered product research — enter any query to get structured recommendations.")

st.divider()

query = st.text_input(
    label="query",
    placeholder="What would you like researched?",
    label_visibility="collapsed",
)

run_btn = st.button("Research", type="primary")

if run_btn:
    if not query.strip():
        st.warning("Please enter a research query.")
        st.stop()

    with st.spinner("Searching the web and analysing findings…"):
        try:
            result = run_research(query.strip())
        except ValueError as e:
            st.error(str(e))
            st.stop()
        except RuntimeError as e:
            st.error(str(e))
            st.stop()
        except Exception as e:
            st.error(f"Unexpected error: {e}")
            st.stop()

    st.divider()

    # ── Research Summary ──────────────────────────────────────────────────────
    st.subheader("Research Summary")
    with st.container(border=True):
        st.markdown(result.summary)

    st.divider()

    # ── Top Recommendations ───────────────────────────────────────────────────
    st.subheader("Top Recommendations")

    products = result.top_products
    for row_start in range(0, len(products), 3):
        row = products[row_start : row_start + 3]
        cols = st.columns(len(row))
        for col, product in zip(cols, row):
            with col:
                with st.container(border=True):
                    st.markdown(f"### {product.name}")
                    st.caption(f"Price Range: {product.price_range}")

                    st.markdown("**Pros**")
                    for pro in product.pros:
                        st.markdown(f"- {pro}")

                    st.markdown("**Cons**")
                    for con in product.cons:
                        st.markdown(f"- {con}")

                    st.markdown(f"**Best For:** {product.best_for}")

    st.divider()

    # ── Final Recommendation ──────────────────────────────────────────────────
    st.subheader("Final Recommendation")
    with st.container(border=True):
        st.info(result.final_recommendation)

    st.divider()

    # ── Sources ───────────────────────────────────────────────────────────────
    st.subheader("Sources")
    for url in result.sources:
        st.markdown(f"- [{url}]({url})")
