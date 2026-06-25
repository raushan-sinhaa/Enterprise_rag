from App.Services.Mistral_service import ask_mistral

response = ask_mistral(
    "Say hello in one sentence."
)

print(response)