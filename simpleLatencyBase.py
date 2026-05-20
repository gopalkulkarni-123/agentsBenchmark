import time
from google import genai

# Setup client
client = genai.Client(api_key="AIzaSyADeYKsa0ZDaCTuZgd61SA-6u057V7ykCs")
model_id = "gemma-4-31b-it" # Or your preferred Gemma variant

sum_t1 = 0
sum_t2 = 0
total_time = 0


def agent_benchmark(i):
    # Start Total Timer
    start_total = time.perf_counter()
    
    # --- TURN 1: Reasoning & Tool Call Generation ---
    start_t1 = time.perf_counter()
    response = client.models.generate_content(
        model=model_id,
        contents="What is the weather in Paris?",
        config={'tools': [{'google_search': {}}]} # Example tool
    )
    end_t1 = time.perf_counter()
    time.sleep(12)
    
    # --- TURN 2: Final Synthesis (Simulated Tool Return) ---
    # In a real agent, you'd execute the tool here.
    start_t2 = time.perf_counter()
    final_response = client.models.generate_content(
        model=model_id,
        contents="The tool says it's 22°C and sunny in Paris. Summarize this."
    )
    end_t2 = time.perf_counter()
    
    end_total = time.perf_counter()
    
    # Results
    print(f"Iteration:{i}")
    print(f"Turn 1 (Reasoning): {(end_t1 - start_t1):.2f}s")
    print(f"Turn 2 (Synthesis): {(end_t2 - start_t2):.2f}s")
    print(f"Total Agentic RTT: {(end_total - start_total):.2f}s")

    total_t1 = end_t1 - start_t1
    total_t2 = end_t2 - start_t2
    total = end_total - start_total

    return total_t1, total_t2, total



for i in range(0, 5):
    t1, t2, t = agent_benchmark(i)
    sum_t1 += t1
    sum_t2 += t2
    total_time += t
    time.sleep(60)