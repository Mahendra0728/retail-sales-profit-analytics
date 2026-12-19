import streamlit as st
import requests

st.title("Retail Sales & Profit Analytics - AI Assistant")
st.write("Ask questions about my Retail Sales & Profit Analytics project")

api_key = st.text_input("Enter your Gemini API Key", type="password")
model = st.text_input("Enter Model Name", value="gemini-3.1-flash-lite")
user_question = st.text_input("Ask your question")

if st.button("Get Answer"):
    if not api_key:
        st.warning("Please enter API Key")
    elif not user_question:
        st.warning("Please ask a question")
    else:
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={api_key}"
        
        question = f"""
        You are a data analyst. Here is my Retail Sales and Profit Analytics project summary:
        Total Records Analyzed: 51,290
        Total Sales: $12.64M
        Total Profit: $1.47M
        Profit Margin: 11.6%
        Total Orders: 25,000
        Average Order Value is around $505.
        Time Period: 2014 to 2017.

        Yearly Trend: Sales and Profit increased every year from 2014 to 2017. 2017 is the highest sales and profit year. Growth is consistent, no year showed decline.
        Monthly Trend: Sales are low in Jan-Feb, increase in Sep-Oct, highest in Nov-Dec due to festive season.

        Category Analysis: Technology is top category in Sales and Profit. Furniture is second in Sales but profit is very low. Office Supplies sales are less but profit margin is stable.
        Sub-Category Analysis: Phones, Chairs, Storage, Tables are high sales sub-categories. Copiers and Phones give high profit. Tables, Bookcases, and Supplies are making loss. Tables loss is mainly due to high discount.

        Region Analysis: Central region is top in Sales. East is second, West is third, South is lowest in Sales and Profit. Central and East together contribute more than half of total sales.
        State Analysis: California and New York are top states in Sales. Texas and Pennsylvania have high sales but low profit / loss due to discount.

        Segment Analysis: Consumer segment gives highest Sales, around half of total sales. Corporate segment is second. Home Office segment sales are less but profit margin is better than Consumer.

        Shipping Analysis: Standard Class is most used, around 60% orders. Second Class and First Class are less. Same Day shipping is very less used and costly.

        Discount Analysis: Discount and Profit have inverse relation. Discount 0-10% orders give good profit. Discount above 20% profit drops sharply. Discount above 40% most orders are in loss. Furniture category gets highest discount, that is why profit is low.

        Key Insights: Technology and Central region drive the business. Furniture sales look high but profit is poor due to discount. Tables sub-category should be controlled. Consumer segment is main customer base. Nov-Dec season is best for sales, company should plan stock before that.

        Question: {user_question}
        Answer in simple points.
        Answer only based on the summary above. If question is not about this Retail project, say: I can only answer questions about this Retail Sales project.
        """
        
        data = {"contents": [{"parts": [{"text": question}]}]}
        response = requests.post(url, json=data)
        answer = response.json()
        
        result = answer['candidates'][0]['content']['parts'][0]['text']
        st.write(result)

st.write("---")
st.write("Answer not helpful?")
st.link_button("Give Feedback", "https://docs.google.com/forms/d/e/1FAIpQLSfZrxWCQllNtrQg0-vXVCsJn0GtbgFVERBd0Y9pWF2DZzv8jA/viewform?usp=publish-editor")