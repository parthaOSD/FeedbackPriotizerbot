# feedback_bot.py
# Rule-based Feedback Prioritizer Agent (Lightweight, dependency-free)

def categorize_feedback(feedback):
    feedback_lower = feedback.lower()
    
    high_keywords = ["error", "crash", "bug", "urgent", "fail"]
    medium_keywords = ["feature", "improve", "add", "update", "suggestion"]
    low_keywords = ["nice", "good", "like", "thanks"]

    priority = "Low"
    action = "Track for review"
    pain_point = "General feedback"

    if any(word in feedback_lower for word in high_keywords):
        priority = "High"
        action = "Immediate fix needed"
        pain_point = next(word for word in high_keywords if word in feedback_lower)
    elif any(word in feedback_lower for word in medium_keywords):
        priority = "Medium"
        action = "Consider adding feature"
        pain_point = next(word for word in medium_keywords if word in feedback_lower)
    elif any(word in feedback_lower for word in low_keywords):
        priority = "Low"
        action = "Track for review"
        pain_point = next(word for word in low_keywords if word in feedback_lower)

    return priority, pain_point, action

# Chat-style interface
print("🤖 Feedback Prioritizer Agent")
print("Type 'exit' to quit.\n")

while True:
    user_input = input("Enter feedback: ")
    if user_input.lower() == "exit":
        print("Agent stopped. ✅")
        break
    priority, pain_point, action = categorize_feedback(user_input)
    print(f"Priority: {priority}")
    print(f"Top Pain Point: {pain_point}")
    print(f"Suggested Action: {action}\n")

