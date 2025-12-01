from transformers import AutoTokenizer, AutoModelForCausalLM
import torch

# Load MPT-7B instruction-tuned model
model_name = "mosaicml/mpt-7b-instruct"
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForCausalLM.from_pretrained(
    model_name,
    device_map="auto",  # Automatically choose GPU or CPU
    torch_dtype="auto"
)

def generate_sql(nl_query: str) -> str:
    """
    Convert natural language query to SQL using MPT-7B
    """
    prompt = f"Convert this to SQL (PostgreSQL): {nl_query}"
    inputs = tokenizer(prompt, return_tensors="pt").to(model.device)
    outputs = model.generate(**inputs, max_new_tokens=150)
    sql_query = tokenizer.decode(outputs[0], skip_special_tokens=True)
    return sql_query
