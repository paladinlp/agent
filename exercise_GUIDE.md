# Prompt Chain + Router Exercise Guide

## 📚 Learning Objectives

This exercise helps you understand:

1. **Prompt Chains** (from `prompt_chain.py`)
   - Sequential processing with multiple prompts
   - Passing output from one step to the next
   - Using dictionary syntax `{"key": chain}` to feed data

2. **Routers** (from `router.py`)
   - Conditional branching based on decisions
   - Using `RunnableBranch` for routing logic
   - Combining classification + delegation

---

## 🎯 Exercise Structure

### **PART 1: Prompt Chain Practice**
- Learn to chain multiple prompts together
- Understand the pattern: `chain1 → {"key": result1} → prompt2`
- Similar to `prompt_chain.py` lines 23-28

**Key Concept:**
```python
# Step 1: Extract info
extraction_chain = prompt1 | llm | parser

# Step 2: Use extracted info in next prompt
full_chain = (
    {"extracted_data": extraction_chain}  # Output of step 1
    | prompt2  # Uses {extracted_data} in template
    | llm
    | parser
)
```

---

### **PART 2: Router Pattern (Manual)**
- Build routing logic WITHOUT LLM first
- Understand `RunnableBranch` conditions
- Practice nested data access `x['key1']['key2']`
- Similar to `router.py` lines 58-70

**Key Concept:**
```python
# Define handlers
branches = {
    "option_a": RunnablePassthrough.assign(output=lambda x: handler_a(x['data'])),
    "option_b": RunnablePassthrough.assign(output=lambda x: handler_b(x['data']))
}

# Route based on conditions
router = RunnableBranch(
    (lambda x: x['decision'] == 'option_a', branches["option_a"]),
    (lambda x: x['decision'] == 'option_b', branches["option_b"]),
    branches["option_a"]  # default
)
```

---

### **PART 3: Complete System**
- Combine LLM classification + routing
- Build the full pattern from `router.py` lines 75-78
- Understand the complete data flow

**Key Concept:**
```python
complete_agent = {
    "decision": classifier_chain,      # LLM makes decision
    "data": RunnablePassthrough()      # Original data passes through
} | router | (lambda x: x['output'])  # Route → extract result
```

---

## 🔑 Key Patterns to Master

### Pattern 1: Prompt Chaining
```
Input → Prompt1 → LLM → Extract → Prompt2 → LLM → Output
```

### Pattern 2: Router
```
Input → Classify → Branch (if A → Handler A, if B → Handler B) → Output
```

### Pattern 3: Combined
```
Input → LLM Classify → Router → Handler → Output
```

---

## 💡 Common Mistakes to Avoid

### ❌ Mistake 1: Forgetting nested access
```python
# Wrong
output=lambda x: handler(x['issue'])

# Right (when data is nested)
output=lambda x: handler(x['data']['issue'])
```

### ❌ Mistake 2: Not preserving data with RunnablePassthrough
```python
# Wrong - loses original data
result = handler(data)

# Right - preserves data + adds output
result = RunnablePassthrough.assign(output=lambda x: handler(x))
```

### ❌ Mistake 3: Incorrect pipe order
```python
# Wrong
chain = llm | prompt | parser  # ❌ prompt must come first

# Right
chain = prompt | llm | parser  # ✅ prompt → llm → parser
```

---

## 📝 Answer the Reflection Questions

### Q1: What is the difference between a "prompt chain" and a "router"?

**Answer:**
- **Prompt Chain**: Sequential processing where output of one step feeds into the next step. All steps execute in order.
- **Router**: Conditional branching where only ONE path executes based on a decision/condition.

**Example:**
- Chain: Extract → Transform → Format (all 3 steps run)
- Router: Classify → IF technical THEN handler_A, ELSE handler_B (only 1 handler runs)

---

### Q2: In router.py line 59, why do we access x['request']['request']?

**Answer:**
Because of how the data is structured in line 75-78:

```python
coordinator_agent = {
    "decision": coordinator_router_chain,
    "request": RunnablePassthrough()  # This wraps input in "request" key
} | delegation_branch
```

**Data flow:**
1. Input: `{"request": "Book a flight"}`
2. After line 75-77: `{"decision": "booker", "request": {"request": "Book a flight"}}`
3. So we need: `x['request']['request']` to get the original string

---

### Q3: What does the pipe operator | do in LangChain?

**Answer:**
The `|` operator chains runnables together, passing output from left to right.

```python
result = prompt | llm | parser
# Equivalent to:
# step1 = prompt.invoke(input)
# step2 = llm.invoke(step1)
# step3 = parser.invoke(step2)
```

---

### Q4: Why use RunnablePassthrough.assign() instead of calling handler directly?

**Answer:**
To preserve the original data while adding new fields.

```python
# Without RunnablePassthrough - loses data
result = handler(x)  # Returns only handler output

# With RunnablePassthrough.assign - keeps everything
result = RunnablePassthrough.assign(output=lambda x: handler(x))
# Returns: {original_data..., "output": handler_result}
```

This is crucial for debugging and passing data through multiple steps.

---

### Q5: When to use prompt chain vs router?

**Answer:**

**Use Prompt Chain when:**
- You need sequential transformations
- Each step builds on previous output
- Example: Extract → Summarize → Translate

**Use Router when:**
- You need conditional logic
- Different inputs require different handlers
- Example: Customer support (technical vs billing vs general)

**Use Both when:**
- First classify, then process differently
- Example: Detect language → Route to language-specific handler

---

## 🎓 Next Steps

After completing this exercise:

1. ✅ Understand prompt chaining patterns
2. ✅ Master router conditional logic
3. ✅ Know when to use each pattern
4. ✅ Can combine both for complex workflows

**Try building:**
- A multi-language support system (classify language → route to translator)
- A document processor (classify doc type → route to specialized parser)
- A smart email responder (classify intent → route to response template)

---

## 🔗 Related Files

- `prompt_chain.py` - Basic chaining example
- `router.py` - Complete router with LLM classification
- `test.py` - RunnablePassthrough practice
- `exercise_prompt_router.py` - This exercise

Good luck! 🚀
