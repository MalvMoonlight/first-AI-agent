import os
import argparse

from dotenv import load_dotenv
from google import genai
from google.genai import types

from prompts import system_prompt
from call_function import available_functions, call_function

def main():
    #load api key for gemini
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError("GEMINI_API_KEY environment variable not set")
    #end
    
    #For user prompt
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args  = parser.parse_args()
    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]
    #end

    #initializing requesr to gemini and geting reponse
    client = genai.Client(api_key=api_key)
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=messages,
        config=types.GenerateContentConfig(tools=[available_functions], system_instruction=system_prompt),
    )
    #end

    #checking metadata
    if not response.usage_metadata:
        raise RuntimeError("No metadata. Failed API request")
    #end
    if args.verbose:
        print(f"User prompt: {args.user_prompt}") #user prompt
        print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}") #Prompt tokens check form metadata
        print(f"Response tokens: {response.usage_metadata.candidates_token_count}") #Response tokens check form metadata
    print("Response:")

    if response.function_calls is None:
        print(response.text)#Response for user prompt

    function_responses = []
    for i in response.function_calls:
        #print(f"Calling function: {i.name}({i.args})")
        result = call_function(i, args.verbose)
        if (
            not result.parts
            or not result.parts[0].function_response
            or not result.parts[0].function_response.response
        ):
            raise RuntimeError(f"Empty function response for {i.name}")
        if args.verbose:
            print(f"-> {result.parts[0].function_response.response}")
        function_responses.append(result.parts[0])

if __name__ == "__main__":
    main()
