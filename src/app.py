import os
import sys
import html


# ============================================================
# 1. Project Path
# ============================================================

ROOT_DIR = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)

sys.path.insert(
    0,
    ROOT_DIR
)


# ============================================================
# 2. Imports
# ============================================================

import streamlit as st

from search import semantic_search
from data_loader import df
from data.surah_names import SURAH_NAMES


# ============================================================
# 3. Page Configuration
# ============================================================

st.set_page_config(
    page_title="Quran Semantic Search",
    page_icon="📖",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ============================================================
# 4. Custom CSS
# ============================================================

st.html(
    """
<style>

    /* ========================================================
       Main Page
       ======================================================== */

    .block-container {
        max-width: 1150px;
        padding-top: 2rem;
        padding-bottom: 4rem;
    }


    /* ========================================================
       Hero Section
       ======================================================== */

    .hero {
        padding: 2.8rem 2rem;
        border-radius: 20px;

        background:
            linear-gradient(
                135deg,
                rgba(19, 78, 74, 0.14),
                rgba(15, 118, 110, 0.04)
            );

        border:
            1px solid
            rgba(15, 118, 110, 0.20);

        margin-bottom: 2rem;

        text-align: center;
    }


    .hero h1 {
        font-size: 2.7rem;
        margin-bottom: 0.8rem;
    }


    .hero p {
        font-size: 1.05rem;
        opacity: 0.75;
        max-width: 720px;
        margin: auto;
        line-height: 1.8;
    }


    /* ========================================================
       Section Labels
       ======================================================== */

    .section-label {
        font-size: 0.82rem;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 1.2px;
        opacity: 0.55;
        margin-bottom: 0.4rem;
    }


    /* ========================================================
       Quran Verse
       ======================================================== */

    .ayah-text {
        direction: rtl;
        text-align: right;

        font-size: 1.5rem;
        line-height: 2.25;

        padding: 1rem 0.5rem;

        font-family:
            "Traditional Arabic",
            "Amiri",
            "Arial",
            sans-serif;
    }


    /* ========================================================
       Result Rank
       ======================================================== */

    .result-rank {
        font-size: 0.8rem;
        font-weight: 700;
        opacity: 0.55;
        letter-spacing: 0.5px;
    }


    /* ========================================================
       Sidebar
       ======================================================== */

    section[data-testid="stSidebar"] {
        border-right:
            1px solid
            rgba(128, 128, 128, 0.15);
    }


    /* ========================================================
       Footer
       ======================================================== */

    .footer {
        text-align: center;
        opacity: 0.5;
        font-size: 0.85rem;
        padding: 1rem;
        line-height: 1.8;
    }

</style>
"""
)


# ============================================================
# 5. Session State
# ============================================================

if "query_input" not in st.session_state:

    st.session_state.query_input = ""


# ============================================================
# 6. Example Query Callback
# ============================================================

def set_example_query(example):
    """
    Put the selected example query
    inside the search input.
    """

    st.session_state.query_input = example


# ============================================================
# 7. Hero Section
# ============================================================

st.html(
    """
<div class="hero">

    <h1>
        📖 Quran Semantic Search
    </h1>

    <p>
        Explore Quran verses through meaning and context,
        not only exact keyword matching.
        <br>
        Ask a question or describe a topic and discover
        semantically related verses.
    </p>

</div>
"""
)


# ============================================================
# 8. Sidebar
# ============================================================

with st.sidebar:

    st.header(
        "⚙️ Search Settings"
    )


    st.caption(
        "Customize the scope of your semantic search."
    )


    st.divider()


    # ========================================================
    # Surah Filter
    # ========================================================

    surah_options = {
        "كل السور": None
    }


    for surah_number in sorted(
        df["surah"].unique()
    ):

        surah_number = int(
            surah_number
        )


        surah_name = SURAH_NAMES.get(
            surah_number,
            f"سورة {surah_number}"
        )


        surah_options[
            surah_name
        ] = surah_number


    selected_surah_name = st.selectbox(
        "اختر نطاق البحث:",
        list(
            surah_options.keys()
        )
    )


    selected_surah = surah_options[
        selected_surah_name
    ]


    # ========================================================
    # Number of Results
    # ========================================================

    top_k = st.slider(
        "Number of Results",
        min_value=1,
        max_value=10,
        value=5
    )


    st.divider()


    # ========================================================
    # About
    # ========================================================

    st.markdown(
        "### 💡 How it works"
    )


    st.caption(
        "Your query is transformed into a semantic "
        "embedding and compared with Quran verse "
        "embeddings using vector similarity search."
    )


    st.caption(
        f"📚 Verses indexed: {len(df):,}"
    )


    st.caption(
        "⚡ Search engine: FAISS"
    )


# ============================================================
# 9. Search Section
# ============================================================

st.html(
    """
<div class="section-label">
    Semantic Search
</div>
"""
)


st.subheader(
    "What would you like to explore?"
)


# ============================================================
# 10. Search Input
# ============================================================

query = st.text_input(
    "Search Query",
    key="query_input",

    placeholder=(
        "مثال: كيف يجب أن يعامل الإنسان والديه؟"
    ),

    label_visibility="collapsed"
)


# ============================================================
# 11. Search Button
# ============================================================

search_button = st.button(
    "🔎 Search Quran",
    type="primary",
    use_container_width=True
)


# ============================================================
# 12. Example Topics
# ============================================================

st.markdown(
    "### ✨ Explore Topics"
)


st.caption(
    "Not sure what to search? "
    "Choose one of these example topics."
)


# ============================================================
# Example Row 1
# ============================================================

col1, col2, col3, col4 = st.columns(
    4
)


with col1:

    st.button(
        "التوبة",
        use_container_width=True,

        on_click=set_example_query,

        args=(
            "كيف يتوب الإنسان إلى الله بعد ارتكاب الذنب؟",
        )
    )


with col2:

    st.button(
        "الوالدين",
        use_container_width=True,

        on_click=set_example_query,

        args=(
            "كيف يجب أن يعامل الإنسان والديه؟",
        )
    )


with col3:

    st.button(
        "الصبر",
        use_container_width=True,

        on_click=set_example_query,

        args=(
            "الصبر على المصائب والشدائد",
        )
    )


with col4:

    st.button(
        "المغفرة",
        use_container_width=True,

        on_click=set_example_query,

        args=(
            "مغفرة الله للذنوب",
        )
    )


# ============================================================
# Example Row 2
# ============================================================

col5, col6, col7, col8 = st.columns(
    4
)


with col5:

    st.button(
        "الصلاة",
        use_container_width=True,

        on_click=set_example_query,

        args=(
            "أهمية الصلاة والمحافظة عليها",
        )
    )


with col6:

    st.button(
        "الصدقة",
        use_container_width=True,

        on_click=set_example_query,

        args=(
            "إعطاء المال للفقراء ومساعدة المحتاجين",
        )
    )


with col7:

    st.button(
        "الزواج",
        use_container_width=True,

        on_click=set_example_query,

        args=(
            "الزواج في الإسلام وحقوق الزوجين",
        )
    )


with col8:

    st.button(
        "العدل",
        use_container_width=True,

        on_click=set_example_query,

        args=(
            "العدل بين الناس وعدم الظلم",
        )
    )


# ============================================================
# 13. More Example Searches
# ============================================================

with st.expander(
    "✨ More example searches"
):

    more_examples = [

        "من هو الله؟",

        "كيف يواجه الإنسان الخوف؟",

        "أهمية شكر الله على النعم",

        "كيف يتعامل الإنسان مع الغضب؟",

        "الرحمة بالناس",

        "جزاء فعل الخير",

        "التوكل على الله",

        "احكام الطلاق والعدة",

        "أهمية طلب العلم",

        "صفات المؤمنين",

        "كيف يكون الإنسان صادقاً؟",

        "أهمية بر الوالدين",

        "جزاء الصابرين",

        "كيف يحافظ الإنسان على الصلاة؟",

        "الرحمة بالفقراء والمحتاجين"
    ]


    for example in more_examples:

        st.button(
            example,

            key=f"example_{example}",

            use_container_width=True,

            on_click=set_example_query,

            args=(
                example,
            )
        )


# ============================================================
# 14. Perform Search
# ============================================================

if search_button:

    # ========================================================
    # Validate Query
    # ========================================================

    if not query.strip():

        st.warning(
            "Please enter a query or choose "
            "one of the example topics."
        )


    else:

        st.divider()


        # ====================================================
        # Semantic Search
        # ====================================================

        with st.spinner(
            "Searching for semantically related verses..."
        ):

            results = semantic_search(
                query=query,
                top_k=top_k,
                surah=selected_surah
            )


        # ====================================================
        # No Results
        # ====================================================

        if len(results) == 0:

            st.info(
                "No matching verses were found."
            )


        # ====================================================
        # Results Found
        # ====================================================

        else:

            st.html(
                """
<div class="section-label">
    Search Results
</div>
"""
            )


            st.header(
                f'Results for "{query}"'
            )


            # =================================================
            # Search Statistics
            # =================================================

            best_score = float(
                results["score"].max()
            )


            stat1, stat2, stat3 = st.columns(
                3
            )


            # -------------------------------------------------
            # Result Count
            # -------------------------------------------------

            stat1.metric(
                "🔎 Results",
                len(results)
            )


            # -------------------------------------------------
            # Best Match
            # -------------------------------------------------

            stat2.metric(
                "🎯 Best Match",
                f"{best_score * 100:.2f}%"
            )


            # -------------------------------------------------
            # Search Scope
            # -------------------------------------------------

            search_scope = (
                "Entire Quran"
                if selected_surah is None
                else selected_surah_name
            )


            stat3.metric(
                "📖 Search Scope",
                search_scope
            )


            st.markdown("")


            # =================================================
            # Similarity Overview
            # =================================================

            with st.expander(
                "📊 Similarity Overview",
                expanded=True
            ):

                chart_data = results[
                    ["score"]
                ].copy()


                chart_data[
                    "Similarity"
                ] = (
                    chart_data["score"]
                    * 100
                )


                chart_data[
                    "Result"
                ] = [

                    f"Result #{i}"

                    for i in range(
                        1,
                        len(chart_data) + 1
                    )
                ]


                chart_data = (
                    chart_data
                    .set_index(
                        "Result"
                    )
                )


                st.bar_chart(
                    chart_data[
                        ["Similarity"]
                    ]
                )


                st.caption(
                    "Higher scores indicate stronger "
                    "semantic similarity between your "
                    "query and the retrieved verse."
                )


            # =================================================
            # Relevant Verses
            # =================================================

            st.markdown(
                "### 📖 Relevant Verses"
            )


            # =================================================
            # Individual Result Cards
            # =================================================

            for rank, (_, row) in enumerate(
                results.iterrows(),
                start=1
            ):

                # =============================================
                # Surah Information
                # =============================================

                surah_number = int(
                    row["surah"]
                )


                surah_name = SURAH_NAMES.get(
                    surah_number,
                    f"سورة {surah_number}"
                )


                ayah_number = int(
                    row["ayah"]
                )


                # =============================================
                # Similarity Score
                # =============================================

                score = float(
                    row["score"]
                )


                percentage = (
                    score * 100
                )


                progress_value = int(
                    max(
                        0,
                        min(
                            100,
                            percentage
                        )
                    )
                )


                # =============================================
                # Result Card
                # =============================================

                with st.container(
                    border=True
                ):

                    header_col, score_col = st.columns(
                        [4, 1]
                    )


                    # =========================================
                    # Result Header
                    # =========================================

                    with header_col:

                        st.html(
                            f"""
<div class="result-rank">
    RESULT #{rank}
</div>
"""
                        )


                        st.subheader(
                            f"{surah_name} · آية {ayah_number}"
                        )


                    # =========================================
                    # Similarity Metric
                    # =========================================

                    with score_col:

                        st.metric(
                            "Similarity",
                            f"{percentage:.2f}%"
                        )


                    # =========================================
                    # Quran Verse
                    # =========================================

                    verse_text = html.escape(
                        str(
                            row["text"]
                        )
                    )


                    st.html(
                        f"""
<div class="ayah-text">
    {verse_text}
</div>
"""
                    )


                    # =========================================
                    # Similarity Progress Bar
                    # =========================================

                    st.progress(
                        progress_value,

                        text=(
                            f"Semantic similarity: "
                            f"{percentage:.2f}%"
                        )
                    )


# ============================================================
# 15. Footer
# ============================================================

st.divider()


st.html(
    """
<div class="footer">

    Quran Semantic Search
    <br>

    Semantic Embeddings · FAISS · Streamlit

</div>
"""
)