import streamlit as st
import matplotlib.pyplot as plt
import seaborn as sns
from preprocessor import preprocess
import analyzer
from matplotlib.backends.backend_pdf import PdfPages
from io import BytesIO
st.set_page_config(
    page_title="Whatsapp chat analyzer",
    layout="wide"
)
st.write("Hello Bro!!!!Welcome to my first Streamlit Application!")
uploaded_file=st.file_uploader(
    "Upload your Whatsapp chat",
    type=['txt']
)
if uploaded_file is not None:
    data=uploaded_file.getvalue().decode('utf-8')
    df=preprocess(data)
    if df.empty:
        st.error("No valid messages found")
        st.stop()
    st.success("Chat processed successfully")


    #overall statistics


    st.header("Overall Statistics")
    col1,col2,col3,col4=st.columns(4)
    col1.metric("Total Messages",analyzer.total_messages(df))
    col2.metric("Total words",analyzer.total_words(df))
    col3.metric("Participants",analyzer.total_users(df))
    col4.metric("Most Active",analyzer.most_active(df))

    #streak and reply time
    col5,col6=st.columns(2)
    col5.metric("Longest streak",str(analyzer.longest_streak(df))+"days")
    col6.metric("Average reply time",str(analyzer.average_reply_time(df)).split('.')[0])
    #Participant comparision
    st.header("Messages per Participant")
    st.bar_chart(analyzer.sender_counts(df))
    #Monthly activity
    st.header("Monthly Activity")
    st.line_chart(analyzer.monthly_activity(df))
    # Daily activity
    st.header("Daily Activity")
    st.line_chart(analyzer.daily_activity(df))
    #heatmap
    st.header("Activity Heatmap")
    fig,ax=plt.subplots(figsize=(14,5),dpi=300)
    sns.heatmap(
        analyzer.activity_heatmap(df),
        cmap='Blues',
        ax=ax
    )
    st.pyplot(fig)
    plt.close(fig)
    # Frequent words
    st.header("Most Frequently Used Words")

    frequent = analyzer.frequent_words(df)

    st.bar_chart(frequent.set_index('Word'))

    # Original dataset
    with st.expander("View Chat Dataset"):
        st.dataframe(df)
        st.header("Download Report")

    pdf_buffer = BytesIO()

    with PdfPages(pdf_buffer) as pdf:

        fig, ax = plt.subplots(figsize=(8.27, 11.69))
        ax.axis('off')

        report = (
            "WhatsApp Chat Analysis\n\n"
            f"Total Messages: {analyzer.total_messages(df)}\n"
            f"Total Words: {analyzer.total_words(df)}\n"
            f"Participants: {analyzer.total_users(df)}\n"
            f"Most Active: {analyzer.most_active(df)}\n"
            f"Longest Streak: {analyzer.longest_streak(df)} days\n"
            f"Average Reply Time: {analyzer.average_reply_time(df)}"
        )

        ax.text(0.05, 0.95, report, fontsize=14, va='top')

        pdf.savefig(fig)
        plt.close(fig)
                # Participant comparison
        fig, ax = plt.subplots(figsize=(10, 6))
        analyzer.sender_counts(df).plot(kind='bar', ax=ax)
        ax.set_title("Messages per Participant")
        ax.set_ylabel("Messages")
        fig.tight_layout()
        pdf.savefig(fig)
        plt.close(fig)

        # Monthly activity
        fig, ax = plt.subplots(figsize=(10, 6))
        analyzer.monthly_activity(df).plot(ax=ax)
        ax.set_title("Monthly Activity")
        ax.set_ylabel("Messages")
        fig.tight_layout()
        pdf.savefig(fig)
        plt.close(fig)

        # Daily activity
        fig, ax = plt.subplots(figsize=(10, 6))
        analyzer.daily_activity(df).plot(ax=ax)
        ax.set_title("Daily Activity")
        ax.set_ylabel("Messages")
        fig.tight_layout()
        pdf.savefig(fig)
        plt.close(fig)

        # Activity heatmap
        fig, ax = plt.subplots(figsize=(14, 6))
        sns.heatmap(analyzer.activity_heatmap(df), cmap='Blues', ax=ax)
        ax.set_title("Activity Heatmap")
        fig.tight_layout()
        pdf.savefig(fig)
        plt.close(fig)

        # Frequently used words
        fig, ax = plt.subplots(figsize=(10, 6))
        frequent = analyzer.frequent_words(df)
        sns.barplot(data=frequent, x='Count', y='Word', ax=ax)
        ax.set_title("Most Frequently Used Words")
        fig.tight_layout()
        pdf.savefig(fig)
        plt.close(fig)
    st.download_button(
        label="Download Analysis PDF",
        data=pdf_buffer.getvalue(),
        file_name="WhatsApp_Analysis.pdf",
        mime="application/pdf"
    )