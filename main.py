from hf import generate_response
import time

def temperature_prompt_activity():
    print("=" * 70)
    print("Temperature Prompt Activity")
    print("=" * 70)

    print("\n TEMPERATURE EXPLORATION")
    base = input("Enter a creative base prompt:").strip()

    for t, label in [(0.1, "LOW (0.1) - Deterministic"),
                 (0.5, "MEDIUM (0.5) - Balanced"),
                 (0.9, "HIGH (0.9) - Creative")]:

        print(f"\n--- {label} ---")
        print(generate_response(base, temperature=t, max_tokens=512))
        time.sleep(1)


# PART 2: Instruction-based prompts

    print("\nPART 2: INSTRUCTION-BASED PROMPTS")
    topic = input("Choose a topic (e.g., climate change, space exploration): ").strip()

    prompts = [
    f"Summarize key facts about {topic} in 3-4 sentences.",
    f"Explain {topic} as if I'm a 10-year-old child.",
    f"Write a pro/con list about {topic}.",
    f"Create a fictional news headline from 2050 about {topic}.",
]
    for i, prompt in enumerate(prompts, 1):
        print(f"\n--- Prompt {i} ---")
        print(generate_response(prompt, temperature=0.7, max_tokens=512))
        time.sleep(1)
    
    # PART 3: Your Prompt
    print("\nPART 3: YOUR PROMPT")
    custom_prompt = input("Create your own prompt for the model: ").strip()
    try:
        temp = float(input("Enter a temperature (0.1 to 1.0): ").strip())
        if not (0.1 <= temp <= 1.0):
            print("Temperature must be between 0.1 and 1.0. Using default 0.7.")
            raise ValueError
    except ValueError:
        print("Invalid input. Using default temperature 0.7.")
        temp = 0.7

    print(f"\n YOUR CUSTOM PROMPT @ TEMPERATURE {temp}")
    print(generate_response(custom_prompt, temperature=temp, max_tokens=512))

    print("\n REFLECTION")
    print("1) What changed when prompts became more specific?")
    print("2) What improved when context was added?")
    print("3) Which prompt felt most useful and why?")
    print("\nCHALLENGE: Create a prompt chain:")
    print("Generate content → rewrite with constraints → create a sequel (try different temps).")


def pseudo_stream(text, delay=0.013):
    for ch in text:
        print(ch, end="", flush=True)
        time.sleep(delay)
    print()


def bonus_stream():
    choice = input("\nBONUS: streaming-like output? (y/n): ").lower().strip()
    if choice == "y":
        p = input("Enter a prompt: ").strip()
        out = generate_response(p, temperature=0.7, max_tokens=512)
        print("\nStreaming-like response (not real streaming):")
        pseudo_stream(out)


if __name__ == "__main__":
    temperature_prompt_activity()
    bonus_stream()