import argparse
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

from prompts import system_prompt
from call_functions import available_functions, call_function

def main():

    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    model_name = os.environ.get("MODEL_NAME")

    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    client = genai.Client(api_key = api_key)
    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

    for _ in range(20):

        response = client.models.generate_content(
            model=model_name,
            contents=messages,
            config=types.GenerateContentConfig(
                system_instruction=system_prompt,
                tools=[available_functions]
            ),
        )

        if response.usage_metadata is None:
            raise RuntimeError("Something went wrong, usage metadata is missing from the response.")
        
        if response.candidates is not None and len(response.candidates) > 0:
            messages.extend([r.content for r in response.candidates])

        prompt_token_count = response.usage_metadata.prompt_token_count
        candidates_token_count = response.usage_metadata.candidates_token_count

        if args.verbose:
            print(f"User prompt: {args.user_prompt}")
            print(f"Prompt tokens: {prompt_token_count}")
            print(f"Response tokens: {candidates_token_count}")

        if response.function_calls:
            function_results = []

            for function_call in response.function_calls:
                function_content = call_function(function_call, verbose=args.verbose)

                if function_content is None or function_content.parts is None or len(function_content.parts) == 0:
                    raise RuntimeError(f"Function call {function_call.name} did not return a valid content object.")

                if function_content.parts[0].function_response is None:
                    raise RuntimeError(f"Function call {function_call.name} did not return a valid function response object.")
                
                if function_content.parts[0].function_response.response is None:
                    raise RuntimeError(f"Function call {function_call.name} did not return a valid response.")
                
                function_results.append(function_content.parts[0])
                
                if args.verbose:
                    print(f"-> {function_content.parts[0].function_response.response}")

            messages.append(types.Content(role="user", parts=function_results))

        else:
            print(response.text)
            return exit(0)
        
    print("Reached maximum number of iterations without a final response.")
    return exit(1)

if __name__ == "__main__":
    main()