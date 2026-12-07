import os
import sys
import asyncio
import httpx
from gtts import gTTS
from dotenv import load_dotenv

sys.stdout.reconfigure(encoding='utf-8')

load_dotenv("backend/.env")

api_key = os.getenv("GROQ_API_KEY")

print(f"=== GROQ API VOICE PIPELINE END-TO-END TEST ===")
print(f"API Key present: {bool(api_key)}")

TEST_PHRASES = [
    {"text": "Hello KrishiPulse", "lang": "en", "expected_intent": "GREETING"},
    {"text": "Will it rain today", "lang": "en", "expected_intent": "WEATHER"},
    {"text": "Should I irrigate my onion today", "lang": "en", "expected_intent": "IRRIGATION"},
    {"text": "My crop leaves have white spots", "lang": "en", "expected_intent": "DISEASE_RISK"},
    {"text": "My name is Trushna", "lang": "en", "expected_intent": "UNKNOWN"},
    {"text": "नमस्कार", "lang": "mr", "expected_intent": "GREETING"},
]

os.makedirs("test_audio", exist_ok=True)

async def test_phrase(phrase_info):
    text = phrase_info["text"]
    lang = phrase_info["lang"]
    expected_intent = phrase_info["expected_intent"]
    
    mp3_path = f"test_audio/{text.replace(' ', '_')[:20]}.mp3"
    
    # 1. Generate real human voice audio file
    tts = gTTS(text=text, lang=lang)
    tts.save(mp3_path)
    
    file_size = os.path.getsize(mp3_path)
    print(f"\n[TESTING] Spoken Text: '{text}' (lang={lang}, size={file_size} bytes)")
    
    # 2. Send directly to Groq Whisper API
    url = "https://api.groq.com/openai/v1/audio/transcriptions"
    headers = {"Authorization": f"Bearer {api_key}"}
    
    with open(mp3_path, "rb") as f:
        audio_bytes = f.read()
        
    files = {
        "file": ("recording.mp3", audio_bytes, "audio/mp3"),
    }
    data = {
        "model": "whisper-large-v3-turbo",
        "language": lang,
        "response_format": "json",
    }
    
    async with httpx.AsyncClient(timeout=30.0) as client:
        resp = await client.post(url, headers=headers, files=files, data=data)
        if resp.status_code != 200:
            print(f"  [ERROR] Status: {resp.status_code}, Body: {resp.text}")
            return False
        
        res_json = resp.json()
        transcript = res_json.get("text", "").strip()
        print(f"  [ASR RESULT] Transcript: '{transcript}'")
        
        # Test Intent Matcher with the ASR result
        import sys
        sys.path.insert(0, "backend")
        from app.intent.matcher import match_intent
        
        match = match_intent(transcript, lang=lang)
        intent = match.get("intent")
        conf = match.get("confidence")
        print(f"  [INTENT MATCH] Intent: {intent} (Confidence: {conf})")
        print(f"  [RESULT] {'PASS' if intent == expected_intent else 'MISMATCH (Expected: ' + expected_intent + ')'}")
        return True

async def run_all():
    for p in TEST_PHRASES:
        await test_phrase(p)

asyncio.run(run_all())
