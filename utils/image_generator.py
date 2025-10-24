import os
import requests
import base64
from PIL import Image
from io import BytesIO
import mimetypes

def generate_image(
    api_key: str,
    prompt: str,
    output_path: str = "generated_image.png",
    input_image_path: str = None,
    aspect_ratio: str = "1:1"
):
    """
    Generates or edits an image using the AI Thuc Chien (Gemini) API.

    Args:
        api_key (str): Your API key for the service.
        prompt (str): The text prompt describing the image to generate or the edits to make.
        output_path (str): The path to save the generated image file.
        input_image_path (str, optional): Path to an input image for editing. 
                                          If None, a new image is generated. Defaults to None.
        aspect_ratio (str, optional): The aspect ratio for the generated image. 
                                      Defaults to "1:1". Supported values include "16:9", "4:3", "1:1", "3:4", "9:16", etc.

    Returns:
        Image.Image: A PIL Image object of the generated image, or None if an error occurred.
    """
    url = "https://api.thucchien.ai/gemini/v1beta/models/gemini-2.5-flash-image-preview:generateContent"
    
    headers = {
        "x-goog-api-key": api_key,
        "Content-Type": "application/json"
    }

    # --- Construct the parts of the request ---
    parts = [{"text": prompt}]

    if input_image_path:
        if not os.path.exists(input_image_path):
            print(f"Error: Input image not found at {input_image_path}")
            return None
        
        # Guess MIME type from file extension
        mime_type, _ = mimetypes.guess_type(input_image_path)
        if not mime_type or not mime_type.startswith("image/"):
            print(f"Error: Could not determine a valid image MIME type for {input_image_path}")
            return None

        # Read image and encode to base64
        with open(input_image_path, "rb") as image_file:
            encoded_string = base64.b64encode(image_file.read()).decode("utf-8")
        
        image_part = {
            "inline_data": {
                "mime_type": mime_type,
                "data": encoded_string
            }
        }
        # As per Gemini docs, for editing, the image part comes after the text prompt
        parts.append(image_part)

    # --- Construct the full payload ---
    payload = {
        "contents": [{"parts": parts}],
        "generationConfig": {
            "imageConfig": {
                "aspectRatio": aspect_ratio
            }
        }
    }

    # --- Make the API request ---
    try:
        response = requests.post(url, json=payload, headers=headers)
        response.raise_for_status()  # Raise an exception for bad status codes (4xx or 5xx)

        response_data = response.json()

        # --- Process the response ---
        if "candidates" in response_data and len(response_data["candidates"]) > 0:
            image_data_b64 = response_data["candidates"][0]["content"]["parts"][0]["inlineData"]["data"]
            image_bytes = base64.b64decode(image_data_b64)
            
            # Create a PIL Image object
            image = Image.open(BytesIO(image_bytes))
            
            # Save the image to the specified path
            image.save(output_path)
            print(f"Successfully generated and saved image to {output_path}")
            
            return image
        else:
            print("Error: No image candidates found in the response.")
            print("Response:", response_data)
            return None

    except requests.exceptions.RequestException as e:
        print(f"An error occurred during the API request: {e}")
        if e.response:
            print("Response Body:", e.response.text)
        return None
    except (KeyError, IndexError) as e:
        print(f"Error parsing the response from the API: {e}")
        print("Response JSON:", response.json())
        return None


if __name__ == '__main__':
    # --- Example Usage ---
    
    # It's recommended to set your API key as an environment variable
    # for security purposes, e.g., export GOOGLE_API_KEY="your_api_key_here"
    my_api_key = "sk-JOlBbmqwSMujLD6n2pM7CQ"

    if not my_api_key:
        print("Error: API_KEY is not set.")
        print("Please set it before running the script.")
    else:
        # --- 1. Text-to-Image Generation Example ---
        print("\n--- Running Text-to-Image Generation Example ---")
        text_prompt = """
        Create an A4 size booklet background image according to Techcombank's brand identity, no text in the image, just create a only background image.
        """
        generate_image(
            api_key=my_api_key,
            prompt=text_prompt,
            output_path="techcombank_f1.png",
            aspect_ratio="16:9"
        )

        # --- 2. Image Editing Example ---
        # First, let's create a dummy image to edit for this example.
        # In a real scenario, you would use an existing image file.
        # print("\n--- Running Image Editing Example ---")
        # dummy_image_path = "/Users/sherlockvn/Desktop/whoami/AIThucChien/R1/note/agm-kv-2025-eng.png"
        # if os.path.exists(dummy_image_path):
        #     edit_prompt = '''
        #         You are an expert in designing slide templates from the following image, please create a slide background template.
        #     '''
        #     generate_image(
        #         api_key=my_api_key,
        #         prompt=edit_prompt,
        #         input_image_path=dummy_image_path,
        #         output_path="slide.png",
        #         aspect_ratio="16:9" # Aspect ratio might be ignored in editing, but we pass it anyway
        #     )
        # else:
        #     print(f"Skipping image editing example because the input file '{dummy_image_path}' was not found.")
