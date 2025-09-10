import requests

def get_joke():
    url = "https://v2.jokeapi.dev/joke/Any"
    response = requests.get(url)
    data = response.json()

    if data["type"] == "single":
        return data["joke"]
    else:
        return f"{data['setup']} \n{data['delivery']}"

if __name__=="__main__":
    print("Joke Bot is readt! Type 'quit' to exit.\n")
    while True:
        user_input = input("You: ")
        if user_input.lower() == "quit":
            print("Bot: Goodbye")
            break
        joke = get_joke()
        print("Bot:", joke, "\n")
