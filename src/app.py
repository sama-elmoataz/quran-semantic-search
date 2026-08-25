import os
import sys
import html
import textwrap

# ============================================================
# Project Path
# ============================================================

ROOT_DIR = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

sys.path.insert(0, ROOT_DIR)


# ============================================================
# Imports
# ============================================================

import streamlit as st

from search import semantic_search
from data_loader import df
from data.surah_names import SURAH_NAMES


# ============================================================
# Page Configuration
# ============================================================

st.set_page_config(
    page_title="Quran Semantic Search",
    page_icon="📖",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ============================================================
# Color Palette
# ============================================================

PRIMARY_GREEN = "#1F6F5C"
DEEP_GREEN = "#164C40"
SOFT_SAGE = "#DCE9E4"
CREAM = "#FAF8F3"
SECONDARY_BG = "#F0F4F1"
TEXT = "#1F2D29"
MUTED_TEXT = "#6B7772"
GOLD = "#C8A75B"
BORDER = "#D9E2DD"


# ============================================================
# HTML Helper
# ============================================================

def render_html(content):
    """
    Render HTML directly instead of passing it through
    Streamlit's Markdown parser.
    """
    st.html(
        textwrap.dedent(content).strip()
    )


# ============================================================
# Custom CSS
# ============================================================

render_html(
    f"""
    <style>

    /* ========================================================
       Main App
    ======================================================== */

    .stApp {{
        background-color: {CREAM};
        color: {TEXT};
    }}

    .block-container {{
        max-width: 1180px;
        padding-top: 2rem;
        padding-bottom: 4rem;
    }}


    /* ========================================================
       Typography
    ======================================================== */

    h1,
    h2,
    h3 {{
        color: {DEEP_GREEN};
    }}

    p {{
        color: {TEXT};
    }}


    /* ========================================================
       Hero Section
    ======================================================== */

    .hero {{
        position: relative;
        overflow: hidden;

        padding: 3.3rem 2rem;

        border-radius: 24px;

        background:
            linear-gradient(
                135deg,
                #E5F0EB 0%,
                #F4F3EA 52%,
                {CREAM} 100%
            );

        border: 1px solid {BORDER};

        text-align: center;

        margin-bottom: 2.4rem;

        box-shadow:
            0 12px 35px rgba(22, 76, 64, 0.05);
    }}


    .hero::before {{
        content: "✦";

        position: absolute;

        top: -55px;
        right: 45px;

        font-size: 180px;

        color: rgba(200, 167, 91, 0.08);

        transform: rotate(20deg);

        pointer-events: none;
    }}


    .hero-badge {{
        display: inline-block;

        background-color: rgba(31, 111, 92, 0.09);

        color: {PRIMARY_GREEN};

        padding: 0.45rem 1rem;

        border-radius: 50px;

        font-size: 0.76rem;

        font-weight: 700;

        letter-spacing: 1px;

        margin-bottom: 1rem;
    }}


    .hero-title {{
        color: {DEEP_GREEN};

        font-size: 2.75rem;

        font-weight: 700;

        margin: 0 0 0.7rem 0;

        line-height: 1.2;
    }}


    .hero-description {{
        color: {MUTED_TEXT};

        font-size: 1.05rem;

        max-width: 720px;

        margin: 0 auto;

        line-height: 1.8;
    }}


    .gold-line {{
        width: 45px;

        height: 3px;

        background-color: {GOLD};

        border-radius: 5px;

        margin: 0.7rem auto 1rem auto;
    }}


    /* ========================================================
       Section Labels
    ======================================================== */

    .section-label {{
        color: {PRIMARY_GREEN};

        font-size: 0.76rem;

        font-weight: 800;

        text-transform: uppercase;

        letter-spacing: 1.4px;

        margin-bottom: 0.3rem;
    }}


    .search-description {{
        color: {MUTED_TEXT};

        font-size: 0.95rem;

        margin-bottom: 1rem;
    }}


    /* ========================================================
       Text Input
    ======================================================== */

    div[data-baseweb="input"] {{
        border-radius: 14px;
    }}


    div[data-baseweb="input"] > div {{
        background-color: #FFFFFF;

        border-radius: 14px;

        border-color: {BORDER};
    }}


    div[data-baseweb="input"] input {{
        color: {TEXT};

        font-size: 1rem;
    }}


    /* ========================================================
       Buttons
    ======================================================== */

    .stButton > button {{
        border-radius: 12px;

        border: 1px solid {BORDER};

        transition:
            transform 0.15s ease,
            box-shadow 0.15s ease,
            border-color 0.15s ease;
    }}


    .stButton > button:hover {{
        border-color: {PRIMARY_GREEN};

        transform: translateY(-1px);

        box-shadow:
            0 5px 15px rgba(22, 76, 64, 0.08);
    }}


    /* ========================================================
       Sidebar
    ======================================================== */

    section[data-testid="stSidebar"] {{
        background-color: {SECONDARY_BG};

        border-right: 1px solid {BORDER};
    }}


    section[data-testid="stSidebar"] h1,
    section[data-testid="stSidebar"] h2,
    section[data-testid="stSidebar"] h3 {{
        color: {DEEP_GREEN};
    }}


    /* ========================================================
       Metrics
    ======================================================== */

    div[data-testid="stMetric"] {{
        background-color: #FFFFFF;

        border: 1px solid {BORDER};

        padding: 1rem 1.1rem;

        border-radius: 16px;

        box-shadow:
            0 5px 15px rgba(22, 76, 64, 0.035);
    }}


    div[data-testid="stMetricLabel"] {{
        color: {MUTED_TEXT};
    }}


    div[data-testid="stMetricValue"] {{
        color: {DEEP_GREEN};
    }}


    /* ========================================================
       Result Cards
    ======================================================== */

    div[data-testid="stVerticalBlockBorderWrapper"] {{
        border-color: {BORDER} !important;

        border-radius: 18px !important;

        background-color: #FFFFFF;

        box-shadow:
            0 7px 22px rgba(22, 76, 64, 0.04);
    }}


    .result-rank {{
        display: inline-block;

        padding: 0.28rem 0.7rem;

        border-radius: 20px;

        background-color: {SOFT_SAGE};

        color: {PRIMARY_GREEN};

        font-size: 0.72rem;

        font-weight: 800;

        letter-spacing: 0.7px;

        margin-bottom: 0.3rem;
    }}


    /* ========================================================
       Quran Verse
    ======================================================== */

    .ayah-container {{
        background:
            linear-gradient(
                135deg,
                #FCFBF7,
                #F8FAF7
            );

        border: 1px solid #E6ECE8;

        border-right: 4px solid {GOLD};

        border-radius: 14px;

        padding: 1.3rem 1.5rem;

        margin-top: 0.7rem;

        margin-bottom: 1rem;
    }}


    .ayah-text {{
        direction: rtl;

        text-align: right;

        color: {DEEP_GREEN};

        font-size: 1.55rem;

        line-height: 2.3;

        font-family:
            "Traditional Arabic",
            "Amiri",
            "Arial",
            sans-serif;
    }}


    /* ========================================================
       Results Intro
    ======================================================== */

    .results-intro {{
        padding: 1rem 1.2rem;

        background-color: #FFFFFF;

        border: 1px solid {BORDER};

        border-radius: 14px;

        margin-bottom: 1.4rem;

        color: {MUTED_TEXT};
    }}


    /* ========================================================
       Expander
    ======================================================== */

    div[data-testid="stExpander"] {{
        background-color: #FFFFFF;

        border-color: {BORDER};

        border-radius: 14px;
    }}


    /* ========================================================
       Footer
    ======================================================== */

    .footer {{
        text-align: center;

        color: {MUTED_TEXT};

        font-size: 0.82rem;

        padding: 1.5rem 0;
    }}


    .footer-title {{
        color: {DEEP_GREEN};

        font-weight: 700;

        margin-bottom: 0.35rem;
    }}


    /* ========================================================
       Mobile
    ======================================================== */

    @media (max-width: 768px) {{

        .hero {{
            padding: 2.4rem 1.2rem;
        }}

        .hero-title {{
            font-size: 2rem;
        }}

        .hero-description {{
            font-size: 0.95rem;
        }}

        .ayah-text {{
            font-size: 1.3rem;
        }}

    }}

    </style>
    """
)


# ============================================================
# Session State
# ============================================================

if "query_input" not in st.session_state:
    st.session_state.query_input = ""


# ============================================================
# Example Query Callback
# ============================================================

def set_example_query(example):
    """
    Update search input before Streamlit recreates
    the text input widget.
    """
    st.session_state.query_input = example


# ============================================================
# Hero Section
# ============================================================

render_html(
    """
    <div class="hero">
        <div class="hero-badge">AI-POWERED SEMANTIC SEARCH</div>
        <div class="hero-title">📖 Quran Semantic Search</div>
        <div class="gold-line"></div>
        <div class="hero-description">
            Explore Quranic verses through meaning and context,
            not only exact keyword matching.
            Ask a question or describe a topic to discover
            semantically related verses.
        </div>
    </div>
    """
)


# ============================================================
# Sidebar
# ============================================================

with st.sidebar:

    st.header("⚙️ Search Settings")

    st.caption(
        "Customize how the semantic search engine "
        "explores the Quran."
    )

    st.divider()


    # --------------------------------------------------------
    # Surah Options
    # --------------------------------------------------------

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
        list(surah_options.keys())
    )


    selected_surah = surah_options[
        selected_surah_name
    ]


    # --------------------------------------------------------
    # Number of Results
    # --------------------------------------------------------

    top_k = st.slider(
        "Number of Results",
        min_value=1,
        max_value=10,
        value=5
    )


    st.divider()


    # --------------------------------------------------------
    # How It Works
    # --------------------------------------------------------

    st.markdown(
        "### 💡 How it works"
    )


    st.caption(
        "Your query is transformed into a semantic "
        "embedding and compared with Quran verse "
        "embeddings using vector similarity search."
    )


    st.markdown(
        f"**📚 {len(df):,}** verses indexed"
    )


    st.markdown(
        "**⚡ FAISS** vector search"
    )


    st.markdown(
        "**🧠 Sentence Transformers** embeddings"
    )


# ============================================================
# Search Section
# ============================================================

render_html(
    """
    <div class="section-label">
        Semantic Search
    </div>
    """
)


st.subheader(
    "What would you like to explore?"
)


render_html(
    """
    <div class="search-description">
        Search naturally in Arabic by describing a topic,
        question, concept, or meaning.
    </div>
    """
)


# ============================================================
# Search Input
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
# Search Button
# ============================================================

search_button = st.button(
    "🔎 Search Quran",
    type="primary",
    use_container_width=True
)


# ============================================================
# Explore Topics
# ============================================================

st.markdown(
    "### ✨ Explore Topics"
)


st.caption(
    "Choose a topic below to quickly try the semantic search."
)


# ============================================================
# Topic Row 1
# ============================================================

col1, col2, col3, col4 = st.columns(4)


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
        " الوالدين",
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
# Topic Row 2
# ============================================================

col5, col6, col7, col8 = st.columns(4)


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
# More Example Searches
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


    example_col1, example_col2 = st.columns(2)


    for index, example in enumerate(
        more_examples
    ):

        column = (
            example_col1
            if index % 2 == 0
            else example_col2
        )


        with column:

            st.button(
                example,
                key=f"more_example_{index}",
                use_container_width=True,
                on_click=set_example_query,
                args=(example,)
            )


# ============================================================
# Perform Search
# ============================================================

if search_button:

    # --------------------------------------------------------
    # Validate Query
    # --------------------------------------------------------

    if not query.strip():

        st.warning(
            "Please enter a query or choose "
            "one of the example topics."
        )


    else:

        st.divider()


        # ----------------------------------------------------
        # Semantic Search
        # ----------------------------------------------------

        with st.spinner(
            "Searching for semantically related verses..."
        ):

            results = semantic_search(
                query=query,
                top_k=top_k,
                surah=selected_surah
            )


        # ----------------------------------------------------
        # No Results
        # ----------------------------------------------------

        if len(results) == 0:

            st.info(
                "No matching verses were found."
            )


        # ----------------------------------------------------
        # Results
        # ----------------------------------------------------

        else:

            render_html(
                """
                <div class="section-label">
                    Search Results
                </div>
                """
            )


            st.header(
                "Semantic Matches"
            )


            safe_query = html.escape(
                query
            )


            render_html(
                f"""
                <div class="results-intro">
                    Showing the verses most semantically
                    related to
                    <strong>{safe_query}</strong>.
                </div>
                """
            )


            # =================================================
            # Statistics
            # =================================================

            best_score = float(
                results["score"].max()
            )


            stat1, stat2, stat3 = st.columns(3)


            with stat1:

                st.metric(
                    "🔎 Results Found",
                    len(results)
                )


            with stat2:

                st.metric(
                    "🎯 Best Match",
                    f"{best_score * 100:.2f}%"
                )


            search_scope = (
                "Entire Quran"
                if selected_surah is None
                else selected_surah_name
            )


            with stat3:

                st.metric(
                    "📖 Search Scope",
                    search_scope
                )


            st.write("")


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
                    chart_data["score"] * 100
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


                chart_data = chart_data.set_index(
                    "Result"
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
            # Result Cards
            # =================================================

            for rank, (_, row) in enumerate(
                results.iterrows(),
                start=1
            ):

                # --------------------------------------------
                # Metadata
                # --------------------------------------------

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


                # --------------------------------------------
                # Similarity Score
                # --------------------------------------------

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


                # --------------------------------------------
                # Result Card
                # --------------------------------------------

                with st.container(
                    border=True
                ):

                    header_col, score_col = st.columns(
                        [4, 1]
                    )


                    # ----------------------------------------
                    # Result Header
                    # ----------------------------------------

                    with header_col:

                        render_html(
                            f"""
                            <div class="result-rank">
                                RESULT #{rank}
                            </div>
                            """
                        )


                        st.subheader(
                            f"{surah_name} · آية {ayah_number}"
                        )


                    # ----------------------------------------
                    # Similarity Metric
                    # ----------------------------------------

                    with score_col:

                        st.metric(
                            "Similarity",
                            f"{percentage:.2f}%"
                        )


                    # ----------------------------------------
                    # Quran Verse
                    # ----------------------------------------

                    verse_text = html.escape(
                        str(
                            row["text"]
                        )
                    )


                    render_html(
                        f"""
                        <div class="ayah-container">
                            <div
                                class="ayah-text"
                                lang="ar"
                                dir="rtl"
                            >
                                {verse_text}
                            </div>
                        </div>
                        """
                    )


                    # ----------------------------------------
                    # Progress Bar
                    # ----------------------------------------

                    st.progress(
                        progress_value,
                        text=(
                            f"Semantic similarity: "
                            f"{percentage:.2f}%"
                        )
                    )


# ============================================================
# Footer
# ============================================================

st.divider()


render_html(
    """
    <div class="footer">
        <div class="footer-title">
            Quran Semantic Search
        </div>

        Semantic Embeddings · FAISS · Streamlit
    </div>
    """
)