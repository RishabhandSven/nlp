def detect_language(text):
    # Placeholder function for language detection
    # This function should implement a language detection algorithm
    # For now, it returns 'en' as the default language
    return 'en'

def translate_text(text, target_language):
    # Placeholder function for text translation
    # This function should implement a translation algorithm or API call
    # For now, it returns the original text as a fallback
    return text

def is_supported_language(language):
    # Check if the provided language is supported
    supported_languages = ['en', 'hi', 'kn', 'bn']  # English, Hindi, Kannada, Bengali
    return language in supported_languages

def auto_detect_and_translate(text):
    # Auto-detect the language of the input text and translate if necessary
    detected_language = detect_language(text)
    if not is_supported_language(detected_language):
        raise ValueError(f"Unsupported language detected: {detected_language}")
    
    # Assuming the target language is English for this example
    target_language = 'en'
    if detected_language != target_language:
        return translate_text(text, target_language)
    
    return text