import os
import argparse
import sys

from dotenv import load_dotenv
from openai import OpenAI
from prompts import system_prompt
from call_function import available_functions, call_function


def load_client() -> OpenAI:
    load_dotenv()
    api_key = os.environ.get("OPENROUTER_API_KEY")

    if api_key == None:
        raise RuntimeError("Could not retrieve API key")

    return OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key,
    )

def init_argparse() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("prompt", type=str, help="prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    return parser.parse_args()

def verbose(response, prompt):
    p_tokens, r_tokens = response.usage.prompt_tokens, response.usage.completion_tokens

    print(f"User prompt: {prompt}")
    print(f"Prompt tokens: {p_tokens}\nResponse tokens: {r_tokens}")
    print(f"Response:\n{response.choices[0].message.content}")

def generate_content(client):
    args = init_argparse()
    prompt = args.prompt
    is_verbose = args.verbose
    is_task_complete = False
    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": prompt},
    ]

    for _ in range(20):
        response = client.chat.completions.create(
            model="openrouter/free",
            messages=messages,
            tools=available_functions,
        )

        # Failed to generate a response
        if response.usage == None:
            raise RuntimeError("Failed API request")

        # Checks if a function was called and prints result, otherwise prints response
        message = response.choices[0].message
        messages.append(message)
        if message.tool_calls != None:
            for tool_call in message.tool_calls:
                result_message = call_function(tool_call, verbose=is_verbose)
                messages.append(result_message)
                if result_message["content"] == "":
                    raise Exception("No content found.")
                if is_verbose:
                    print(f"->\n{result_message['content']}")
        else:
            if is_verbose:
                verbose(response, prompt)
                is_task_complete = True
                break
            else:
                print(f"Answer:\n{message.content}")
                is_task_complete = True
                break

    if not is_task_complete:
        print("Something has gone wrong...could not complete task.")
        sys.exit(1)




def main():
    client = load_client()
    generate_content(client)


if __name__ == "__main__":
    main()
