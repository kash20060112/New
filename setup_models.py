from transformers import AutoModelForQuestionAnswering, AutoTokenizer

# Download question-answering model
model_name = "distilbert-base-cased-distilled-squad"
AutoModelForQuestionAnswering.from_pretrained(model_name)
AutoTokenizer.from_pretrained(model_name)

print(f"Model {model_name} has been successfully downloaded and cached.")
