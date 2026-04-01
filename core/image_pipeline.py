from transformers import pipeline

# Load image captioning model
captioner = pipeline(
    "image-to-text",
    model="Salesforce/blip-image-captioning-base"
)

def get_image_caption(image_path):
    result = captioner(image_path)
    return result[0]['generated_text']