import os
from dotenv import load_dotenv
from openai import OpenAI
import argparse
from prompts import system_prompt
from call_function import available_functions
import json
from call_function import call_function
import sys


def main():

    load_dotenv()
    api_key = os.environ.get("OPENROUTER_API_KEY")
    if api_key is None:
        raise RuntimeError("API key is not valid or is not set up")

    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key,
    )

    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    # Now we can access `args.user_prompt`

    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user","content": args.user_prompt}
    ]

    for iteration in range(20):
        # call the model, handle responses, etc.
        response = client.chat.completions.create(
            model="nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free",
            messages=messages,
            tools=available_functions,
        )

        if response.usage is None:
            raise RuntimeError("Failed API request")

        if args.verbose:
            print(f"User prompt: {args.user_prompt}")
            print(f"Prompt tokens: {response.usage.prompt_tokens}")
            print(f"Response tokens: {response.usage.completion_tokens}")

        message = response.choices[0].message
        messages.append(message)
        verbose: bool = False

        if len(sys.argv)  > 1:
            verbose = "--verbose" in sys.argv

        if message.tool_calls is not None:
            for tool_call in message.tool_calls:
                result_message = call_function(tool_call, verbose)

                if result_message["content"] is None:
                    raise Exception("Empty conntent result")

                if verbose:
                    print(f"-> {result_message['content']}")

                messages.append(result_message)
        else:
            print("Final response:\n")
            print(f"{message.content}")
            break

        if iteration == 19:
            sys.exit('Maximum number of iterations reached. Program stopped for security reasons.')


if __name__ == "__main__":
    main()
