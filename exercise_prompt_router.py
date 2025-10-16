# ============================================================
# Comprehensive Exercise: Prompt Chain + Router Pattern
# ============================================================
# This exercise combines concepts from:
# - prompt_chain.py: Sequential prompt chaining
# - router.py: Intelligent routing based on LLM decisions
#
# SCENARIO: Build a Customer Support Agent System
# ============================================================

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough, RunnableBranch

# Uncomment below if you have LLM access
from langchain_openai import ChatOpenAI
import os
from dotenv import load_dotenv

load_dotenv()
llm = ChatOpenAI(
    temperature=0,
    api_key=os.environ.get('DEEPSEEK_API_KEY'),
    base_url="https://api.deepseek.com/v1",
    model="deepseek-chat",
)


print("=" * 70)
print("Customer Support Agent System - Exercise")
print("=" * 70)

# ============================================================
# PART 1: Understanding Prompt Chains (from prompt_chain.py)
# ============================================================
# Goal: Build a 2-step chain that processes customer messages
# Step 1: Extract the issue type (technical/billing/general)
# Step 2: Format the response based on extracted issue type


print("\n" + "=" * 70)
print("PART 1: Prompt Chain Practice")
print("=" * 70)

# TODO 1.1: Create the first prompt to extract issue type
# Input: customer message
# Output: One word - "technical", "billing", or "general"
# Hint: Look at prompt_chain.py line 12-14 for template syntax

# Your code here:
# prompt_classify = ChatPromptTemplate.from_template(
#     "Analyze this customer message and classify it as 'technical', 'billing', or 'general':\n\n{customer_message}\n\nOutput only one word."
# )


# TODO 1.2: Create the second prompt to generate a response template
# Input: issue_type (from step 1)
# Output: A formatted response template
# Hint: This prompt takes the output from the first prompt
prompt_template = ChatPromptTemplate.from_template(
    "{text_input} 为用户的请求，从请求中请分辨出，用户输入的请求类型只输出这三种类型中的其中一种：technical, billing, or general"
)

# Your code here:
# prompt_respond = ChatPromptTemplate.from_template(
#     "Create a professional response template for a {issue_type} issue. Include placeholders for specific details."
# )

prompt_respond = ChatPromptTemplate.from_template(
    "告诉我你的输入是什么。不要显示其他{issue_type}"
)


# TODO 1.3: Build the chain (requires LLM)
# Hint: Look at prompt_chain.py lines 23-28 for the pattern
# Pattern: {key: chain1} | prompt2 | llm | parser


classification_chain = prompt_template | llm | StrOutputParser()

user_input = "你好，我随便问问"


# Your code here:

full_respone_chain = (
    {"issue_type": classification_chain} | prompt_respond | llm | StrOutputParser()
)

result = full_respone_chain.invoke({"text_input": user_input})
print(result)

# classification_chain = prompt_classify | llm | StrOutputParser()
#
# full_response_chain = (
#     {"issue_type": classification_chain}
#     | prompt_respond
#     | llm
#     | StrOutputParser()
# )

print("from django.utils.translation import ugettext_lazy as _")
# TODO 1.4: Test your chain
# test_message = "My credit card was charged twice for the same order."
# result = full_response_chain.invoke({"customer_message": test_message})
# print(f"\nClassified as: [should show issue type]")
# print(f"Response template:\n{result}")


# ============================================================
# PART 2: Understanding Routers (from router.py)
# ============================================================
# Goal: Route customer requests to different handlers WITHOUT LLM
# We'll simulate the routing logic manually first

print("\n" + "=" * 70)
print("PART 2: Router Pattern Practice (Manual Routing)")
print("=" * 70)

# TODO 2.1: Define three handler functions
# Each handler should return a different response


def technical_handler(issue: str) -> str:
    """Handle technical support issues"""
    # Your code here:
    # return f"Technical Support Response: ..."
    pass


def billing_handler(issue: str) -> str:
    """Handle billing issues"""
    # Your code here:
    # return f"Billing Department Response: ..."
    pass


def general_handler(issue: str) -> str:
    """Handle general inquiries"""
    # Your code here:
    # return f"General Support Response: ..."
    pass


# TODO 2.2: Create branches dictionary (like router.py line 58-62)
# Hint: Use RunnablePassthrough.assign() to add "output" field
# Remember the nested access pattern: x['data']['issue']

# Your code here:
# branches = {
#     "technical": RunnablePassthrough.assign(output=lambda x: technical_handler(x['data']['issue'])),
#     "billing": RunnablePassthrough.assign(output=lambda x: ?),
#     "general": RunnablePassthrough.assign(output=lambda x: ?)
# }


# TODO 2.3: Create RunnableBranch for routing (like router.py line 66-70)
# The branch should check x['category'] and route accordingly

# Your code here:
# support_router = RunnableBranch(
#     (lambda x: x['category'] == 'technical', branches["technical"]),
#     (lambda x: ?, ?),
#     branches["general"]  # default
# )


# TODO 2.4: Test the manual router
# test_input = {
#     "category": "billing",
#     "data": {"issue": "Double charged"}
# }
# result = support_router.invoke(test_input)
# print(f"\nRouter output: {result['output']}")


# ============================================================
# PART 3: Combine Prompt Chain + Router (Advanced)
# ============================================================
# Goal: Build a complete system like router.py lines 75-78
# Step 1: LLM classifies the issue (prompt chain)
# Step 2: Route to appropriate handler based on classification

print("\n" + "=" * 70)
print("PART 3: Complete System (Prompt Chain + Router)")
print("=" * 70)

# TODO 3.1: Create a classification prompt
# Input: customer_issue
# Output: "technical", "billing", or "general"

# Your code here:
# classifier_prompt = ChatPromptTemplate.from_messages([
#     ("system", "Classify customer issues into: technical, billing, or general. Output only one word."),
#     ("user", "{customer_issue}")
# ])


# TODO 3.2: Build the classifier chain (requires LLM)
# Your code here:
# classifier_chain = classifier_prompt | llm | StrOutputParser()


# TODO 3.3: Build the complete agent (like router.py line 75-78)
# This combines:
# - classification chain (makes decision)
# - original request (passes through)
# - router (routes based on decision)
# - final extraction (gets output)

# Your code here:
# complete_agent = {
#     "category": classifier_chain,
#     "data": RunnablePassthrough()
# } | support_router | (lambda x: x['output'])


# TODO 3.4: Test the complete system
# test_cases = [
#     {"issue": "My app keeps crashing on startup"},
#     {"issue": "I was charged twice this month"},
#     {"issue": "What are your business hours?"}
# ]
#
# for test in test_cases:
#     result = complete_agent.invoke(test)
#     print(f"\nInput: {test['issue']}")
#     print(f"Output: {result}")


# ============================================================
# CHALLENGE: Add a 4th route for "urgent" issues
# ============================================================
# Requirements:
# 1. Add urgent_handler() function
# 2. Modify classifier to detect urgent keywords (NOW, ASAP, EMERGENCY)
# 3. Update branches dictionary
# 4. Update RunnableBranch with new condition
# 5. Test with: "URGENT: System is down NOW!"

print("\n" + "=" * 70)
print("CHALLENGE: Add urgent issue handling")
print("=" * 70)

# Your code here:
# def urgent_handler(issue: str) -> str:
#     return f"PRIORITY ALERT: Escalating urgent issue: {issue}"


# ============================================================
# Reflection Questions (Answer in comments)
# ============================================================
# Q1: What is the difference between a "prompt chain" and a "router"?
# A1:

# Q2: In router.py line 59, why do we access x['request']['request']?
# A2:

# Q3: What does the pipe operator | do in LangChain?
# A3:

# Q4: Why do we use RunnablePassthrough.assign() instead of just calling the handler directly?
# A4:

# Q5: When would you use a prompt chain vs a router in a real application?
# A5:


print("\n" + "=" * 70)
print("Exercise Complete!")
print("Check your answers and test your implementation")
print("=" * 70)
