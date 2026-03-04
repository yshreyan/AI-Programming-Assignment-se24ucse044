import random

ai_responses = [
    "I think that is interesting.",
    "Can you explain more?",
    "I am not sure about that.",
    "That sounds logical."
]

print("Judge asks a question:")
question = input()

print("\nResponses:")

print("Participant 1:", random.choice(ai_responses))
print("Participant 2:", "That depends on the situation, but I would say yes.")