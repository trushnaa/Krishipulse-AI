import re
import sys

sys.stdout.reconfigure(encoding='utf-8')

INTENT_KEYWORDS = {
    "GREETING": [
        "hello", "hi", "hey", "good morning", "good afternoon", "good evening",
        "namaste", "नमस्ते", "नमस्कार", "हॅलो", "हाय", "राम राम"
    ],
    "THANKS": [
        "thank you", "thanks", "thankyou", "धन्यवाद", "शुक्रिया", "आभारी आहे"
    ],
    "HELP": [
        "help", "can you help", "what can you do", "मदत", "मदद", "मला मदत करा"
    ],
    "IRRIGATION": [
        "irrigate", "irrigation", "water my field", "water the crop", "should i water",
        "watering", "when to water", "water",
        "सिंचाई", "पानी देना", "खेत में पानी", "सिंचाई करनी है", "पानी की जरूरत", "पानी",
        "पाणी द्या", "शेतात पाणी", "सिंचन", "पाणी लागेल का", "कांद्याला पाणी", "पाणी"
    ],
    "DISEASE_RISK": [
        "disease", "disease risk", "crop disease", "fungal", "blast", "blight",
        "white spots", "yellow leaves", "wilting", "spotted leaves", "pest", "insect",
        "spots", "yellowing",
        "बीमारी", "रोग", "सफेद धब्बे", "पत्ते पीले", "मुरझाना", "फफूंदी", "कीड़ा",
        "पांढरे डाग", "पाने पिवळी", "कोमेजणे", "कीड"
    ],
    "WEATHER": [
        "weather", "rain", "raindrop", "storm", "flood", "cyclone", "extreme weather", "will it rain",
        "मौसम", "बारिश", "तूफान", "बाढ़", "क्या बारिश होगी",
        "हवामान", "पाऊस", "वादळ", "पाऊस पडणार का"
    ],
    "PMFBY_INSURANCE": [
        "insurance", "pmfby", "crop damage", "damage report", "claim",
        "बीमा", "फसल नुकसान", "क्लेम",
        "विमा", "पीक नुकसान", "दावा"
    ],
    "MARKET": [
        "price", "market", "mandi rate", "onion price", "rate",
        "दाम", "भाव", "मंडी भाव", "प्याज का भाव",
        "दर", "कांद्याचा भाव", "बाजार भाव"
    ]
}

def match_intent_robust(transcript: str, lang: str = "en") -> dict:
    if not transcript or not transcript.strip():
        return {"intent": "UNKNOWN", "confidence": 0.0, "action": "unknown", "matched_phrase": None}

    # Normalize text by removing punctuation
    text = transcript.lower().strip()
    clean_text = re.sub(r'[^\w\s\u0900-\u097F]', ' ', text)
    words = set(clean_text.split())

    for intent, keywords in INTENT_KEYWORDS.items():
        for kw in keywords:
            kw_clean = kw.lower().strip()
            # If multi-word phrase (e.g. "white spots", "good morning")
            if " " in kw_clean:
                if re.search(r'(?:\b|\s|^)' + re.escape(kw_clean) + r'(?:\b|\s|$)', clean_text, re.IGNORECASE):
                    return {
                        "intent": intent,
                        "confidence": 1.0,
                        "action": "accept",
                        "matched_phrase": kw
                    }
            else:
                # Single word match against tokens
                if kw_clean in words:
                    return {
                        "intent": intent,
                        "confidence": 1.0,
                        "action": "accept",
                        "matched_phrase": kw
                    }

    return {"intent": "UNKNOWN", "confidence": 0.0, "action": "unknown", "matched_phrase": None}

# Test test phrases
test_cases = [
    "Hello Krishi Pulse!",
    "Will it rain today?",
    "Should I irrigate my onion today?",
    "My crop leaves have white spots.",
    "My name is Trasna.",
    "नमस्कार",
    "आज कांद्याला पाणी कधी द्यायचे?",
    "आज पाऊस पडणार आहे का?"
]

for tc in test_cases:
    res = match_intent_robust(tc)
    print(f"'{tc}' -> Intent: {res['intent']} (Matched: {res['matched_phrase']})")

