import io
from PIL import Image
from transformers import pipeline


class LLMManager:
    def __init__(
        self,
        fine_tuned_model_id: str,
        medgemma_1_5_model_id: str,
        device: str = "cpu",
    ) -> None:
        self.fine_tuned_model_id = fine_tuned_model_id
        self.medgemma_1_5_model_id = medgemma_1_5_model_id
        self.device = device
        self.fine_tuned_llm_pipe = None
        self.medgemma_1_5_llm_pipe = None
        self._load_pipelines()

    def _load_pipelines(self) -> None:
        print("Loading local LLM model... This might take a while.")
        try:
            self.fine_tuned_llm_pipe = pipeline(
                "image-text-to-text",
                model=self.fine_tuned_model_id,
                device=self.device,
            )
            print("Local LLM model loaded successfully.")
        except Exception as e:
            print(f"Failed to load local LLM model: {e}")
            self.fine_tuned_llm_pipe = None

        try:
            self.medgemma_1_5_llm_pipe = pipeline(
                "image-text-to-text",
                model=self.medgemma_1_5_model_id,
                device=self.device,
            )
            print("Local LLM model loaded successfully.")
        except Exception as e:
            print(f"Failed to load local LLM model: {e}")
            self.medgemma_1_5_llm_pipe = None

    def is_ready(self) -> bool:
        return self.fine_tuned_llm_pipe is not None and self.medgemma_1_5_llm_pipe is not None

    def get_professional_advice(self, image_content: bytes) -> str:
        prompt = (
            "Describe the condition of the skin using professional terminology (brief) "
            "and provide reasonable advice (brief). "
            "And guide users to observe and record key physical signs, "
            "facilitating the provision of sufficient information to doctors when seeking medical treatment."
        )
        try:
            image = Image.open(io.BytesIO(image_content))
            messages = [
                {
                    "role": "system",
                    "content": [
                        {
                            "type": "text",
                            "text": "You are an expert dermatologist. Analyze this image for any skin conditions.",
                        }
                    ],
                },
                {
                    "role": "user",
                    "content": [
                        {"type": "text", "text": prompt},
                        {"type": "image", "image": image},
                    ],
                },
            ]
            output = self.medgemma_1_5_llm_pipe(text=messages, max_new_tokens=500)
            return output[0]["generated_text"][-1]["content"]
        except Exception as e:
            print(f"Error processing image with LLM: {e}")
            return "Error analyzing image. Please try again."

    def get_std_risk_level(self, image_content: bytes) -> str:
        tissue_classes = [
            "A: high risk STD",
            "B: low risk STD",
            "C: health or other disease",
        ]
        options = "\n".join(tissue_classes)
        prompt = f"What is the most likely type of skin disease in the picture?\n{options}"
        try:
            image = Image.open(io.BytesIO(image_content))
            messages = [
                {
                    "role": "system",
                    "content": [
                        {
                            "type": "text",
                            "text": "You are an expert dermatologist. Analyze this image for any skin conditions.",
                        }
                    ],
                },
                {
                    "role": "user",
                    "content": [
                        {"type": "text", "text": prompt},
                        {"type": "image", "image": image},
                    ],
                },
            ]
            output = self.fine_tuned_llm_pipe(text=messages, max_new_tokens=20)
            return output[0]["generated_text"][-1]["content"]
        except Exception as e:
            print(f"Error processing image with LLM: {e}")
            return "Error analyzing image. Please try again."
