# Prompt Engineering

## What is Prompt Engineering?
Prompt engineering is the process of designing and improving instructions given to an AI model so that it produces useful, accurate, and relevant responses.

## Why is it important?
- It helps the model understand the task clearly.
- It improves the relevance and structure of responses.
- It reduces ambiguity and unnecessary output.
- It helps control response format, tone, and length.

## Common Prompting Techniques

### 1. Zero-Shot Prompting
Give the model a task directly without examples.

Example: Explain Artificial Intelligence to a beginner in simple English.

### 2. Few-Shot Prompting
Provide a few examples so the model can follow the expected pattern.

Example:

Input: Machine Learning  
Output: Computers learning patterns from data.

Input: Cloud Computing  
Output: Using internet-based servers to store data and run applications.

Input: Artificial Intelligence  
Output:

### 3. Role-Based Prompting
Ask the model to respond from a particular role or perspective.

Example: Act as a computer science teacher and explain Artificial Intelligence to a beginner.

### 4. Clear Constraints
Specify requirements such as format, audience, scope, and word limit.

Example: Explain Artificial Intelligence in simple English. Include a definition, three real-world examples, and one analogy. Keep the answer under 150 words.

## Basic Prompt vs Improved Prompt

**Basic:** Explain Artificial Intelligence.

**Improved:** Act as a computer science teacher. Explain Artificial Intelligence to a beginner using simple English. Include a definition, three real-world examples, and one simple analogy. Keep the answer under 150 words.

The improved prompt gives the model a clear role, audience, content requirements, language level, and length limit.

## Best Practices
- Be specific and clear.
- Provide context when needed.
- Break complex tasks into smaller steps.
- Mention the expected output format.
- Include examples when a particular response pattern is required.
- Review and refine prompts based on the output.

## Practical Exercise
The prompt comparison implementation is available in [prompt_engineering.py](../exercises/prompt_engineering.py).

## Conclusion
Good prompts guide AI models toward more useful and consistent responses. Prompt engineering is an important skill for building reliable AI applications.
