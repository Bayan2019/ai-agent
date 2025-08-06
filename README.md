# Ai Agent

## Ch 1. LLMs

### Python Setup

1. Create a new project
```sh
uv init your-project-name
cd your-project-name
```
2. Create a virtual environment at the top level of your project directory
```sh
uv venv
```
3. Activate the virtual environment:
```sh
source .venv/bin/activate
```
4. Use uv to add two dependencies to the project. 
They will be added to the file pyproject.toml:
```sh
uv add google-genai==1.12.1
uv add python-dotenv==1.1.0
```


### Gemini

Products like:
* ChatGPT
* Claude
* Cursor
* Google Gemini

... are all powered by LLMs. 

You can think of tokens as the currency of LLMs. 
They are the way that LLMs measure how much text they have to process. 
Tokens are roughly 4 characters for most models. 
It's important when working with LLM APIs to understand how many tokens you're using.

### Input

### Messages

LLM APIs aren't typically used in a "one-shot" manner.

They work the same way ChatGPT works: in a conversation. 
The conversation has a history, and if we keep track of that history, then with each new prompt, the model can see the entire conversation and respond within the larger context of the conversation.

### Verbose

## Ch 2. Functions

### Calculator

### Get Files

We need to give our agent the ability to do stuff. 
We'll start with giving it the ability to list the contents of a directory and see the file's metadata (name and size).

### Get File Content

### Write File

### Run Python

## Ch 3. Functions Calling

### System Prompt

### Function Declaration

So we've written a bunch of functions that are LLM friendly (text in, text out), but how does an LLM actually call a function?

Well the answer is that... it doesn't. At least not directly. It works like this:

1. We tell the LLM which functions are available to it
2. We give it a prompt
3. It describes which function it wants to call, and what arguments to pass to it
4. We call that function with the arguments it provided
5. We return the result to the LLM

We're using the LLM as a decision-making engine, but we're still the ones running the code.

### More Declarations

### Calling

## Ch 4. Agents