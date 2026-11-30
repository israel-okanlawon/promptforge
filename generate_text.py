
# Import the OpenAI client for accessing GPT models
from openai import OpenAI

# Import the local configuration module containing the API key
import app_config

# Import Click to build the command-line interface
import click


# Initialize the OpenAI client with the configured API key
client = OpenAI(api_key=app_config.api_key)


# Create a command group for the PromptForge CLI application
@click.group()
def cli():
    """PromptForge: A GPT-powered text generation tool."""
    pass


# Define a command for generating text with a GPT model
@cli.command()

# Allow the user to select the GPT model
@click.option("--model", default="gpt-4.1-mini", show_default=True, help="GPT model to use.")

# Accept the prompt as a command-line argument
@click.option("--prompt", required=True, help="Text prompt for the GPT model.")

# Set the maximum number of output tokens
@click.option("--max-output-tokens", default=100, type=int, show_default=True, help="Maximum output tokens.")

# Control the randomness of the model's responses
@click.option("--temperature", default=0.1, type=float, show_default=True, help="Sampling temperature.")

# Define the function that executes the text generation command
def generate_text(model, prompt, max_output_tokens, temperature):

    # Send the prompt and generation parameters to the OpenAI API
    response = client.responses.create(
        model=model,
        input=prompt,
        max_output_tokens=max(max_output_tokens, 16),
        temperature=temperature
    )

    # Display the generated text in the terminal
    click.echo(response.output_text.strip())


# Define a command for extracting keywords from text
@cli.command()

# Allow the user to select the GPT model
@click.option("--model", default="gpt-4.1-mini", show_default=True, help="GPT model to use.")

# Accept the text to be analyzed as a command-line argument
@click.option("--prompt", required=True, help="Text from which to extract keywords.")

# Set the maximum number of output tokens
@click.option("--max-output-tokens", default=100, type=int, show_default=True, help="Maximum output tokens.")

# Control the randomness of the model's responses
@click.option("--temperature", default=0.1, type=float, show_default=True, help="Sampling temperature.")

# Define the function that executes the keyword extraction command
def extract_keywords(model, prompt, max_output_tokens, temperature):

    # Send the prompt and example conversations to the OpenAI API
    response = client.responses.create(
        model=model,
        input=[
            {
                "role": "system",
                "content": "You will be provided with a block of text. Extract the important keywords and key phrases from it. Return the keywords as a comma-separated list. Do not add explanations."
            },
            {
                "role": "user",
                "content": """A flying saucer seen by a guest house, a 7ft alien-like figure coming out of a hedge and a "cigar-shaped" UFO near a school yard.

These are just some of the 450 reported extraterrestrial encounters from one of the UK's largest mass sightings in a remote Welsh village.

The village of Broad Haven has since been described as the "Bermuda Triangle" of mysterious craft sightings and sightings of strange beings.

Residents who reported these encounters across a single year in the late seventies have now told their story to the new Netflix documentary series 'Encounters', made by Steven Spielberg's production company.

It all happened back in 1977, when the Cold War was at its height and Star Wars and Close Encounters of the Third Kind - Spielberg's first science fiction blockbuster - dominated the box office."""
            },
            {
                "role": "assistant",
                "content": "flying saucer, guest house, 7ft alien-like figure, hedge, cigar-shaped UFO, school yard, extraterrestrial encounters, UK, mass sightings, remote Welsh village, Broad Haven, Bermuda Triangle, mysterious craft sightings, strange beings, residents, late seventies, Netflix documentary series, Steven Spielberg, production company, 1977, Cold War, Star Wars, Close Encounters of the Third Kind, science fiction blockbuster, box office."
            },
            {
                "role": "user",
                "content": """Each April, in the village of Maeliya in northwest Sri Lanka, farmers gather under a large banyan tree to celebrate the annual water-sharing ceremony.

The tradition is closely connected to the village reservoir, locally known as a wewa, which supplies water to the surrounding rice paddies. Community members participate in rituals, share food prepared with coconut milk, and offer blessings for a successful harvest.

The ceremony also reinforces the importance of traditional irrigation systems, cooperation among farmers, and community-led water management."""
            },
            {
                "role": "assistant",
                "content": "April, Maeliya, northwest Sri Lanka, farmers, banyan tree, annual water-sharing ceremony, reservoir, wewa, rice paddies, irrigation systems, coconut milk, blessings, harvest, traditional agriculture, community cooperation, water management."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        max_output_tokens=max(max_output_tokens, 16),
        temperature=temperature
    )

    # Display the extracted keywords in the terminal
    click.echo(response.output_text.strip())


# Run the CLI application when this script is executed directly
if __name__ == "__main__":
    cli()
