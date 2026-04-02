from rich.console import Console
from app.ai_engine import ai_chat, TOOLS
from app.console_ui import show_banner

console = Console()

def main():
    show_banner()

    messages = [
        {"role":"system","content":"You are an AI file manager assistant."}
    ]

    while True:
        user_input = console.input("[green]You:[/green] ")

        if user_input.lower() in ("exit", "quit"):
            break

        messages.append({"role": "user", "content": user_input})

        response = ai_chat(messages)

        if response.message.tool_calls:
            for tool_call in response.message.tool_calls:
                tool_name = tool_call.function.name
                args = tool_call.function.arguments
                result = TOOLS[tool_name](**args)

                messages.append({"role":"tool","content":result})

                final = ai_chat(messages)
                console.print("[magenta]AI:[/magenta]", final.message.content)
                messages.append(final.message)

        else:
            console.print("[magenta]AI:[/magenta]", response.message.content)
            messages.append(response.message)

if __name__ == "__main__":
    main()