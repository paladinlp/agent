# RunnablePassthrough Basic Exercises
# Focus on understanding RunnablePassthrough fundamentals

from langchain_core.runnables import RunnablePassthrough

print("=" * 60)
print("RunnablePassthrough Basic Exercises")
print("=" * 60)

# ============================================================
# Exercise 1: Basic Passthrough
# Goal: Understand how RunnablePassthrough works
# ============================================================
# TODO: Create a RunnablePassthrough instance and pass data through it
# Input: {"name": "Alice", "age": 30}
# Expected output: {"name": "Alice", "age": 30} (exactly the same)

print("\n[Exercise 1] Basic Passthrough")
# Write your code here:
from langchain_core.runnables import RunnablePassthrough

passthrough = RunnablePassthrough()
input_data = {"name": "Alice", "age": 30}
result = passthrough.invoke(input_data)
print("Input:", input_data)
print("Output:", result)


# ============================================================
# Exercise 2: Add One Field with assign()
# Goal: Learn to use RunnablePassthrough.assign()
# ============================================================
# TODO: Add a new field "adult" to indicate if age >= 18
# Input: {"name": "Bob", "age": 25}
# Expected: {"name": "Bob", "age": 25, "adult": True}






print("\n[Exercise 2] Add One Field")
# Write your code here:

passthrough_with_adult = RunnablePassthrough().assign(
adult = lambda x : x['age'] >= 18)
input_data = {"name": "Bob", "age": 19}
result = passthrough_with_adult.invoke(input_data)
print("Input:", input_data)
print("Output:", result)



# passthrough_with_adult = RunnablePassthrough.assign(
#     adult=lambda x: ?
# )
# input_data = {"name": "Bob", "age": 25}
# result = ?
# print("Output:", result)


# ============================================================
# Exercise 3: Add Multiple Fields
# Goal: Add multiple calculated fields at once
# ============================================================
# TODO: Add two fields
# Input: {"width": 5, "height": 10}
# Add:
#   - "area": width * height
#   - "perimeter": (width + height) * 2
# Expected: {"width": 5, "height": 10, "area": 50, "perimeter": 30}

print("\n[Exercise 3] Add Multiple Fields")
# Write your code here:

passthrough_rect = RunnablePassthrough().assign(
    area=lambda x : x["width"] * x["height"],
    perimeter=lambda x : (x["width"] + x["height"]) * 2
)
input_data = {"width": 5, "height": 10}
result = passthrough_rect.invoke(input_data)
print("Input:", input_data)
print("Output:", result)


# passthrough_rect = RunnablePassthrough.assign(
#     area=?,
#     perimeter=?
# )
# input_data = {"width": 5, "height": 10}
# result = ?
# print("Output:", result)


# ============================================================
# Exercise 4: Nested Data Access (Like router.py line 59)
# Goal: Understand nested dictionary access x['key1']['key2']
# ============================================================
# TODO: Extract data from nested structure
# Input: {
#     "user": {
#         "info": {
#             "name": "Charlie",
#             "score": 95
#         }
#     }
# }
# Add: "message" field with "Hello, [name]! Your score is [score]"
# Expected: {..., "message": "Hello, Charlie! Your score is 95"}

print("\n[Exercise 4] Nested Data Access")
# Write your code here:
input_data = {
    "user": {
        "info": {
            "name": "Charlie",
            "score": 95
        }       
    }
}
passthrough_nested = RunnablePassthrough().assign(
    
    message = lambda x: f"hello, {x['user']['info']['name']}! your score is {x['user']['info']['score']}"
    
    
   
    
)

result = passthrough_nested.invoke(input_data)
print("Input:", input_data)
print("Output:", result)

# passthrough_nested = RunnablePassthrough.assign(
#     message=lambda x: ?  # How to access nested name and score?
# )
# result = ?
# print("Output:", result)


# ============================================================
# Exercise 5: Call External Function
# Goal: Use external functions in assign()
# ============================================================
# TODO: Create a temperature converter
# Input: {"city": "New York", "celsius": 25}
# Requirements:
#   1. Define function: celsius_to_fahrenheit(c) = c * 9/5 + 32
#   2. Add "fahrenheit" field using assign
# Expected: {"city": "New York", "celsius": 25, "fahrenheit": 77.0}

print("\n[Exercise 5] Call External Function")
# Write your code here:
# def celsius_to_fahrenheit(celsius):
#     return ?
#



def celsius_to_fahrenheit(celsius):
    return celsius * 9/5 + 32

passthrough_temp = RunnablePassthrough().assign(
    fahrenheit=lambda x: celsius_to_fahrenheit(x['celsius'])
)
input_data = {"city": "New York", "celsius": 25}
result = passthrough_temp.invoke(input_data)
print("Output:",result)
# passthrough_temp = RunnablePassthrough.assign(
#     fahrenheit=lambda x: celsius_to_fahrenheit(?)
# )
# input_data = {"city": "New York", "celsius": 25}
# result = ?
# print("Output:", result)


print("\n" + "=" * 60)
print("Complete exercises one by one!")
print("Uncomment code and test as you go")
print("=" * 60)
