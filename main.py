from agent import run_agent

print("🌤️ AI Weather Agent (type 'exit' to stop)\n")

while True:
    city = input("Enter city: ")

    if city.lower() == "exit":
        print("Goodbye 👋")
        break

    result = run_agent(city)
    print(result)