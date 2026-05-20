import time
from google import genai
from google.genai.errors import APIError

# Setup client safely (Best practice: export GEMINI_API_KEY="your_key" in terminal)
client = genai.Client()
model_id = "gemma-4-31b-it" 

sum_t1 = 0
sum_t2 = 0
total_time = 0

def agent_benchmark(i):
    print(f"\n--- Starting Iteration {i} ---")
    start_total = time.perf_counter()
    
    # --- TURN 1: Reasoning & Tool Call Generation ---
    start_t1 = time.perf_counter()
    try:
        response = client.models.generate_content(
            model=model_id,
            contents="What is the weather in Paris?",
            config={'tools': [{'google_search': {}}]} 
        )
        end_t1 = time.perf_counter()
        print(f"Turn 1 completed in {(end_t1 - start_t1):.2f}s")
    except APIError as e:
        print(f"❌ Turn 1 crashed with error: {e}")
        return 0, 0, 0

    # 🛑 THE FIX: Force the script to pause for 12 seconds here.
    # This prevents the Google AI Studio gateway from throwing a 500/429 error
    # when transitioning between the agent's planning and execution phase.
    print("Pacing request pipeline... sleeping for 12 seconds...")
    time.sleep(12.0)

    # --- TURN 2: Final Synthesis (Simulated Tool Return) ---
    start_t2 = time.perf_counter()
    try:
        final_response = client.models.generate_content(
            model=model_id,
            contents="The tool says it's 22°C and sunny in Paris. Summarize this."
        )
        end_t2 = time.perf_counter()
        print(f"Turn 2 completed in {(end_t2 - start_t2):.2f}s")
    except APIError as e:
        print(f"❌ Turn 2 crashed with error: {e}")
        return (end_t1 - start_t1), 0, (time.perf_counter() - start_total)
    
    end_total = time.perf_counter()
    
    total_t1 = end_t1 - start_t1
    total_t2 = end_t2 - start_t2
    total = end_total - start_total

    print(f"🚀 Total Agentic RTT (Including internal pacing): {total:.2f}s")
    return total_t1, total_t2, total


# Run the loop
for i in range(0, 3): # Tested for multiple iterations
    t1, t2, t = agent_benchmark(i)
    sum_t1 += t1
    sum_t2 += t2
    total_time += t
    
    # Leave a healthy 15-second pause before starting the next complete agent loop
    if i < 2:
        print("Sleeping 15 seconds before starting next iteration...")
        time.sleep(15)