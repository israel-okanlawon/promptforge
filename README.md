# PromptForge — GPT-Powered Text Generation Tool

## Overview

**PromptForge** is a Python-based text generation tool powered by OpenAI's GPT models. It demonstrates how to integrate Large Language Models (LLMs) into Python applications using the OpenAI API.

The project provides two ways to interact with GPT models:

- **Jupyter Notebook:** An interactive environment for experimenting with prompts, generating text and extracting keywords.
- **Command-Line Interface (CLI):** A configurable terminal application built with Click, supporting multiple GPT-powered commands.

PromptForge was developed as a practical learning project to explore GPT model integration, prompt engineering and the development of LLM-powered applications.

## Features

- Integrates Python applications with OpenAI GPT models.
- Generates text from user-defined prompts.
- Extracts important keywords and key phrases from text.
- Demonstrates few-shot prompting through example conversations.
- Supports configurable GPT model selection in the CLI.
- Controls maximum output-token limits.
- Adjusts response randomness using the temperature parameter.
- Provides an interactive Jupyter Notebook interface.
- Provides a multi-command CLI using Click.
- Uses a separate configuration file to manage the OpenAI API key.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| OpenAI API | Access to GPT models |
| OpenAI Python SDK | Communicate with GPT models |
| Click | Build the command-line interface |
| Jupyter Notebook | Interactive development and experimentation |
| Conda | Python environment management |
| Git & GitHub | Version control and project hosting |

## Project Structure

```text
promptforge/
│
├── gpt_text_generation.ipynb   # Interactive GPT text generation and keyword extraction
├── generate_text.py            # Multi-command CLI application
├── app_config.py               # OpenAI API key configuration
├── .gitignore                  # Files excluded from Git
├── requirements.txt            # Project dependencies
└── README.md                   # Project documentation
```

**Note:** `app_config.py` contains the API key and is intentionally excluded from version control. You must create this file locally before running the application.

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/israel-okanlawon/promptforge.git
```

Navigate into the project directory:

```bash
cd promptforge
```

### 2. Create and Activate a Conda Environment

```bash
conda create --name promptforge python=3.11
```

Activate the environment:

```bash
conda activate promptforge
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Your OpenAI API Key

Create a file named `app_config.py` in the project root directory.

Add the following:

```python
# Store your OpenAI API key
api_key = "your_openai_api_key"
```

Replace the placeholder with your actual OpenAI API key.

**Important:** Never share your API key or commit `app_config.py` to GitHub. The file is included in `.gitignore` to prevent accidental exposure.

## Usage

PromptForge supports two methods of interaction: Jupyter Notebook and Command-Line Interface.

### 1. Jupyter Notebook

Start Jupyter Notebook:

```bash
jupyter notebook
```

Open `gpt_text_generation.ipynb` from the Jupyter interface.

The notebook provides two main functionalities.

#### A. Text Generation

The `generate_text()` function accepts a user-defined prompt and maximum output-token limit, sends the request to the selected GPT model and returns the generated response.

Example:

```python
prompt = "Write a professional email introducing an AI solution to a business owner."

max_output_tokens = 150

print(generate_text(prompt, max_output_tokens))
```

#### B. Keyword Extraction

The `extract_keywords()` function identifies important keywords and key phrases from a supplied block of text.

It uses few-shot prompting, providing the model with two example conversations containing sample text and their expected keyword-extraction results before processing the user's input.

Example:

```python
prompt = """Artificial intelligence is transforming healthcare
through medical imaging, predictive analytics and automated
patient monitoring."""

max_output_tokens = 100

print(extract_keywords(prompt, max_output_tokens))
```

### 2. Command-Line Interface (CLI)

The CLI application provides two commands for interacting with GPT models.

#### A. Generate Text

Generate text directly from the terminal:

```bash
python generate_text.py generate-text --prompt "Write a professional email introducing an AI solution to a business owner."
```

Specify the GPT model:

```bash
python generate_text.py generate-text --model gpt-4.1-mini --prompt "Generate five marketing ideas for a small business."
```

Customize the output-token limit:

```bash
python generate_text.py generate-text --prompt "Explain artificial intelligence." --max-output-tokens 200
```

Adjust the temperature:

```bash
python generate_text.py generate-text --prompt "Generate creative business names." --temperature 0.7
```

#### B. Extract Keywords

Extract keywords from a block of text:

```bash
python generate_text.py extract-keywords --prompt "Artificial intelligence is transforming healthcare through medical imaging, predictive analytics and automated patient monitoring."
```

Customize the output-token limit:

```bash
python generate_text.py extract-keywords --prompt "Artificial intelligence is transforming healthcare through medical imaging, predictive analytics and automated patient monitoring." --max-output-tokens 150
```

#### C. Explore CLI Help

Display all available commands:

```bash
python generate_text.py --help
```

View the options for text generation:

```bash
python generate_text.py generate-text --help
```

View the options for keyword extraction:

```bash
python generate_text.py extract-keywords --help
```

## Understanding the Generation Parameters

| Parameter | Description |
|---|---|
| `model` | Specifies the GPT model used for text generation or keyword extraction. |
| `prompt` | The instruction or text supplied to the model. |
| `max_output_tokens` | Sets the maximum number of tokens the model can generate. |
| `temperature` | Controls the randomness of the generated response. |

A lower temperature generally produces more consistent and predictable responses, while a higher temperature allows for greater variation.

## Prompting Approach: Few-Shot Prompting

PromptForge's keyword extraction functionality demonstrates **few-shot prompting**.

Rather than providing the model with only an instruction, the application supplies two example conversations. Each example contains:

1. A user message with a block of text.
2. An assistant response containing the expected keywords and key phrases.

The model then receives a new user-provided text and applies the demonstrated extraction pattern.

This approach illustrates how examples within a prompt can guide an LLM towards a desired response format and task behaviour.

## Potential Business and Organizational Applications

The functionality demonstrated in PromptForge can serve as a foundation for practical AI-powered applications, including:

- **Business Communications:** Drafting professional emails, letters and customer responses.
- **Marketing:** Generating content ideas, product descriptions and promotional copy.
- **Administration:** Assisting with reports, meeting summaries and routine documentation.
- **Content Analysis:** Identifying important keywords and key phrases from documents, articles and reports.
- **Information Processing:** Supporting the organization and categorization of textual information.
- **Customer Support:** Supporting the generation of responses to frequently asked questions.

These are potential applications of the underlying technology, rather than features already implemented in PromptForge.

## Learning Objectives

Through this project, I explored:

- Connecting Python applications to GPT models using the OpenAI API.
- Initializing and using the OpenAI Python client.
- Generating text with the OpenAI Responses API.
- Passing user-defined prompts to an LLM.
- Controlling model output using generation parameters.
- Implementing few-shot prompting using example conversations.
- Extracting keywords and key phrases from text.
- Creating interactive workflows with Jupyter Notebook.
- Building multi-command applications with Click.
- Organizing application configuration separately from application logic.

## Limitations

PromptForge is a foundational learning implementation, not a production-ready AI application.

Current limitations include:

- Requires an active internet connection to access the OpenAI API.
- Requires a valid OpenAI API key.
- Does not include persistent conversation history.
- Does not include a graphical user interface.
- Does not implement advanced error handling or API usage monitoring.
- Uses fixed few-shot examples for keyword extraction.

## Future Improvements

Potential improvements include:

- Adding conversation history and multi-turn interactions.
- Supporting additional GPT models.
- Implementing more advanced prompt templates.
- Allowing users to customize few-shot examples.
- Adding API error handling and usage tracking.
- Developing a web-based interface.
- Exploring integration with business automation workflows.

## Learning Context

This project was developed as part of my practical learning journey through **Section 31: LLMs Module — Getting Started With GPT Models** in *The AI Engineer Course 2026: Complete AI Engineer Bootcamp*.

The implementation builds on the concepts and practical exercises covered in the course, providing an opportunity to experiment with GPT model integration, prompt engineering, few-shot prompting and multiple application interfaces.

## Author

**Israel Okanlawon**

AI & Robotics Product Engineer | AI Engineering | AI Automation | Robotics

- **GitHub:** [israel-okanlawon](https://github.com/israel-okanlawon)

---

*Building practical solutions, one project at a time.*