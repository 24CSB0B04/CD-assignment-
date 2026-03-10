from transformers import T5Tokenizer, T5ForConditionalGeneration
import torch

# Load fine-tuned model
model = T5ForConditionalGeneration.from_pretrained("t5_compiler_model")
tokenizer = T5Tokenizer.from_pretrained("t5_compiler_model")

device = torch.device("cpu")
model.to(device)

def generate_explanation(error_text):
    input_text = "explain compiler error: " + error_text

    input_ids = tokenizer(
        input_text,
        return_tensors="pt",
        truncation=True,
        max_length=32
    ).input_ids.to(device)

    outputs = model.generate(
        input_ids,
        max_length=50,
        num_beams=4,
        early_stopping=True
    )

    return tokenizer.decode(outputs[0], skip_special_tokens=True)


# Test examples
test_errors = [
    "expected ';' before 'cout'",
    "undeclared identifier x",
    "invalid character '@'"
]

for err in test_errors:
    print("\nERROR:", err)
    print("EXPLANATION:", generate_explanation(err))