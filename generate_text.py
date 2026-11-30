# Import the OpenAI client for accessing GPT models
from openai import OpenAI

# Import the local configuration module containing the API key
import app_config

# Import Click to build the command-line interface
import click


# Initialize the OpenAI client with the configured API key
client = OpenAI(api_key=app_config.api_key)


# Define a CLI command for generating text with a GPT model
@click.command()

# Allow the user to select the GPT model; use gpt-4.1-mini by default
@click.option("--model", default="gpt-4.1-mini", help="GPT model to use.")

# Accept the prompt as a command-line argument
@click.option("--prompt", required=True, help="Text prompt for the GPT model.")

# Set the maximum number of output tokens; default is 100
@click.option("--max_output_tokens", default=100, type=int, help="Maximum output tokens.")

# Control the randomness of the model's responses; default is 0.1
@click.option("--temperature", default=0.1, type=float, help="Sampling temperature.")

# Define the function that executes the CLI command
def generate_text(model, prompt, max_output_tokens, temperature):

    # Send the prompt and generation parameters to the OpenAI API
    response = client.responses.create(
        model=model,  # Specify the GPT model
        input=prompt,  # Supply the prompt
        max_output_tokens=max_output_tokens,  # Limit the output token count
        temperature=temperature  # Set the generation randomness
    )

    # Display the generated text in the terminal
    print(response.output_text.strip())


# Run the CLI command when this script is executed directly
if __name__ == "__main__":
    generate_text()