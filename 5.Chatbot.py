# Assignment:
# Develop an Elementary Chatbot for Customer Interaction Application

print("====================================")
print(" Welcome to Online Shopping Support ")
print("====================================")

# Infinite loop so chatbot keeps running
while True:

    print("\nHow can I help you?")
    user = input("You: ").lower()

    # Greetings
    if user == "hello" or user == "hi":
        print("Bot: Hello! Welcome to our store.")

    # Store timings
    elif "timing" in user or "hours" in user:
        print("Bot: Our store is open from 9 AM to 9 PM.")

    # Order status
    elif "order" in user:
        print("Bot: Please enter your Order ID on our website to track your order.")

    # Return policy
    elif "return" in user:
        print("Bot: Products can be returned within 7 days of delivery.")

    # Payment methods
    elif "payment" in user:
        print("Bot: We accept UPI, Debit Card, Credit Card, and Net Banking.")

    # Product availability
    elif "available" in user or "product" in user:
        print("Bot: Please tell the product name to check availability.")

    # Exit condition
    elif user == "bye" or user == "exit":
        print("Bot: Thank you for visiting. Have a nice day!")
        break

    # Default response
    else:
        print("Bot: Sorry, I did not understand your question.")