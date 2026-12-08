import streamlit as st
from backend import run_query

st.title('NLP Text 2 SQL Q & A')

question = st.text_input("Ask question about company database")

if st.button('Run'):
    if not question.strip():
        st.warning('Please enter valid question')
    else:
        with st.spinner('Thinking...'):
            try:
                sql_query, result = run_query(question)

                st.subheader("Generated SQL")
                st.code(sql_query, language = 'sql')

                st.subheader('Result')
                if result:
                    st.write(result)
                else:
                    st.info('No Rows returned')

            except Exception as e:
                st.error(str(e))