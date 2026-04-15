from src.textSummarizer.config.configuration import ConfigurationManager
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM

class PredictionPipeline:
    def __init__(self):
        self.config = ConfigurationManager().get_model_evaluation_config()

    def predict(self, text):
        tokenizer = AutoTokenizer.from_pretrained(self.config.tokenizer_path)
        gen_kwargs = {"length_penalty": 0.8, "num_beams": 8, "max_length": 128}

        print("Dialogue:")
        print(text)

        loaded_model = AutoModelForSeq2SeqLM.from_pretrained(self.config.model_path)

        inputs = tokenizer(text, return_tensors="pt", max_length=1024, truncation=True)
        summary_ids = loaded_model.generate(inputs["input_ids"], **gen_kwargs)
        model_summary = tokenizer.batch_decode(summary_ids, skip_special_tokens=True, clean_up_tokenization_spaces=True)[0]

        print("\nModel Summary:")
        print(model_summary)

        return model_summary