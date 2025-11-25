"""
Speech to Image Generation using MonsterAPI
Takes audio input in any language and generates images based on speech content
Features:
- Speech-to-text conversion (multilingual)
- Image generation using MonsterAPI
- Supports multiple languages
- Stores generated images
"""

import speech_recognition as sr
import requests
import os
import json
import base64
from typing import Optional
from datetime import datetime
from pathlib import Path
import time

class SpeechToImageGenerator:
    """Speech to Image Generation System"""
    
    def __init__(self, api_key: Optional[str] = None):
        """Initialize the Speech to Image Generator"""
        self.api_key = api_key or os.getenv('MONSTER_API_KEY')
        
        if not self.api_key:
            print("⚠ WARNING: MonsterAPI key not found")
            print("Set it using: set MONSTER_API_KEY='your-api-key'")
        
        # Initialize speech recognizer
        self.recognizer = sr.Recognizer()
        
        # Create output directory
        self.output_dir = Path("generated_images")
        self.output_dir.mkdir(exist_ok=True)
        
        # Track generation history
        self.history = []
        
        print("✓ Speech to Image Generator initialized!")
        print("  Output directory: ./generated_images")
        print(f"  Models supported: STABILITY_AI, REALISTIC_VISION")
    
    def listen_audio(self, language: str = 'en-US', timeout: int = 15) -> Optional[str]:
        """
        Listen to audio from microphone
        
        Args:
            language: Language code (e.g., 'en-US', 'hi-IN', 'es-ES', 'fr-FR')
            timeout: Recording timeout in seconds
        
        Returns:
            Transcribed text or None
        """
        try:
            print(f"\n🎤 Listening ({language})... (Speak now)")
            
            with sr.Microphone() as source:
                # Adjust for ambient noise
                self.recognizer.adjust_for_ambient_noise(source, duration=1)
                
                # Listen to audio
                audio_data = self.recognizer.listen(source, timeout=timeout)
            
            print("🔄 Processing speech...")
            
            # Try Google Speech Recognition
            try:
                text = self.recognizer.recognize_google(audio_data, language=language)
                print(f"✓ Recognized: {text}")
                return text
            except sr.UnknownValueError:
                print("✗ Could not understand audio. Please speak clearly.")
                return None
            except sr.RequestError:
                print("✗ Error with speech recognition service")
                return None
        
        except sr.UnknownValueError:
            print("✗ Could not understand audio")
            return None
        except sr.RequestError as e:
            print(f"✗ Error: {e}")
            return None
        except Exception as e:
            print(f"✗ Error: {e}")
            return None
    
    def generate_image_monster_api(self, prompt: str, model: str = "STABILITY_AI") -> Optional[dict]:
        """
        Generate image using MonsterAPI
        
        Args:
            prompt: Image generation prompt
            model: Model to use (STABILITY_AI or REALISTIC_VISION)
        
        Returns:
            Generation result with image URL
        """
        try:
            if not self.api_key:
                print("✗ MonsterAPI key not configured")
                return None
            
            # MonsterAPI endpoint
            url = "https://api.monsterapi.ai/v1/generate"
            
            headers = {
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json"
            }
            
            # Prepare payload
            payload = {
                "model": model,
                "prompt": prompt,
                "quality": "high",
                "width": 512,
                "height": 512,
                "steps": 50,
                "guidance_scale": 7.5,
                "seed": None,
                "nsfw_filter": True
            }
            
            print(f"\n🎨 Generating image using {model}...")
            print(f"   Prompt: {prompt}")
            
            # Send request
            response = requests.post(url, json=payload, headers=headers, timeout=60)
            
            if response.status_code == 200:
                result = response.json()
                print("✓ Image generation initiated!")
                return result
            else:
                print(f"✗ Error: {response.status_code} - {response.text}")
                return None
        
        except requests.Timeout:
            print("✗ Request timeout")
            return None
        except Exception as e:
            print(f"✗ Error: {e}")
            return None
    
    def generate_image_local(self, prompt: str) -> str:
        """
        Generate image using local method (placeholder for demonstration)
        Uses Hugging Face API as alternative
        """
        try:
            # Using Hugging Face API (free tier)
            hf_token = os.getenv('HF_API_TOKEN')
            
            if not hf_token:
                print("\n⚠ Using placeholder image generation")
                print("To enable real generation, set HF_API_TOKEN environment variable")
                
                # Create a placeholder image
                image_path = self.create_placeholder_image(prompt)
                return image_path
            
            print(f"\n🎨 Generating image: {prompt}")
            
            url = "https://api-inference.huggingface.co/models/stabilityai/stable-diffusion-2"
            
            headers = {"Authorization": f"Bearer {hf_token}"}
            
            response = requests.post(
                url,
                headers=headers,
                json={"inputs": prompt},
                timeout=60
            )
            
            if response.status_code == 200:
                # Save image
                image_filename = self.save_generated_image(response.content, prompt)
                return image_filename
            else:
                print(f"✗ Error: {response.status_code}")
                return None
        
        except Exception as e:
            print(f"✗ Error: {e}")
            return None
    
    def create_placeholder_image(self, prompt: str) -> str:
        """Create a placeholder image for demonstration"""
        try:
            from PIL import Image, ImageDraw, ImageFont
            
            # Create image
            img = Image.new('RGB', (512, 512), color=(100, 150, 200))
            draw = ImageDraw.Draw(img)
            
            # Add text
            text = f"Generated from: {prompt[:50]}"
            
            # Try to use default font, fallback to default if not available
            try:
                font = ImageFont.truetype("arial.ttf", 20)
            except:
                font = ImageFont.load_default()
            
            # Draw text
            bbox = draw.textbbox((0, 0), text, font=font)
            text_width = bbox[2] - bbox[0]
            text_height = bbox[3] - bbox[1]
            x = (512 - text_width) // 2
            y = (512 - text_height) // 2
            
            draw.text((x, y), text, fill=(255, 255, 255), font=font)
            
            # Save image
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"speech_to_image_{timestamp}.png"
            filepath = self.output_dir / filename
            
            img.save(filepath)
            print(f"✓ Placeholder image created: {filepath}")
            
            return str(filepath)
        
        except ImportError:
            print("⚠ PIL not available. Install with: pip install Pillow")
            return None
        except Exception as e:
            print(f"✗ Error creating placeholder: {e}")
            return None
    
    def save_generated_image(self, image_data: bytes, prompt: str) -> str:
        """Save generated image"""
        try:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            
            # Clean prompt for filename
            clean_prompt = prompt.replace(' ', '_')[:30]
            filename = f"image_{clean_prompt}_{timestamp}.png"
            filepath = self.output_dir / filename
            
            # Save image
            with open(filepath, 'wb') as f:
                f.write(image_data)
            
            print(f"✓ Image saved: {filepath}")
            
            # Add to history
            self.history.append({
                'prompt': prompt,
                'filename': filename,
                'timestamp': timestamp,
                'path': str(filepath)
            })
            
            return str(filepath)
        
        except Exception as e:
            print(f"✗ Error saving image: {e}")
            return None
    
    def process_speech_to_image(self, language: str = 'en-US', 
                               model: str = "STABILITY_AI") -> Optional[str]:
        """
        Main function to process speech and generate image
        """
        # Step 1: Listen to audio
        transcribed_text = self.listen_audio(language)
        
        if not transcribed_text:
            print("✗ No text captured")
            return None
        
        # Step 2: Enhance prompt (optional)
        enhanced_prompt = self.enhance_prompt(transcribed_text)
        print(f"\n✨ Enhanced prompt: {enhanced_prompt}")
        
        # Step 3: Generate image
        image_path = self.generate_image_local(enhanced_prompt)
        
        return image_path
    
    def enhance_prompt(self, text: str) -> str:
        """Enhance the prompt for better image generation"""
        # Add artistic descriptors
        artistic_terms = [
            "beautiful", "detailed", "high quality", "professional",
            "artistic", "stunning", "cinematic"
        ]
        
        if not any(term in text.lower() for term in artistic_terms):
            enhanced = f"{text}, beautiful, detailed, high quality, artistic"
        else:
            enhanced = text
        
        return enhanced
    
    def view_history(self):
        """View generation history"""
        print("\n" + "="*60)
        print("GENERATION HISTORY")
        print("="*60 + "\n")
        
        if not self.history:
            print("No images generated yet")
            return
        
        for i, item in enumerate(self.history, 1):
            print(f"{i}. Prompt: {item['prompt']}")
            print(f"   File: {item['filename']}")
            print(f"   Time: {item['timestamp']}\n")
    
    def save_history(self, filename: Optional[str] = None):
        """Save generation history"""
        if filename is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"speech_to_image_history_{timestamp}.json"
        
        try:
            with open(filename, 'w') as f:
                json.dump(self.history, f, indent=2)
            
            print(f"✓ History saved to {filename}")
        except Exception as e:
            print(f"✗ Error saving history: {e}")
    
    def run_interactive(self):
        """Interactive mode"""
        print("\n" + "="*60)
        print("SPEECH TO IMAGE GENERATOR")
        print("="*60)
        print("\nSupported Languages:")
        print("  en-US (English)")
        print("  hi-IN (Hindi)")
        print("  es-ES (Spanish)")
        print("  fr-FR (French)")
        print("  de-DE (German)")
        print("  ja-JP (Japanese)")
        print("  zh-CN (Mandarin)")
        print("\nCommands:")
        print("  - Speak to generate image")
        print("  - 'list' to view language options")
        print("  - 'history' to view generation history")
        print("  - 'save' to save history")
        print("  - 'exit' to quit")
        print("="*60 + "\n")
        
        while True:
            try:
                command = input("\n📝 Enter command or language (e.g., 'en-US', 'hi-IN'): ").strip().lower()
                
                if command == 'exit' or command == 'quit':
                    print("✓ Thank you for using Speech to Image Generator!")
                    self.save_history()
                    break
                
                elif command == 'history':
                    self.view_history()
                
                elif command == 'save':
                    self.save_history()
                
                elif command in ['en-us', 'en', 'english']:
                    self.process_speech_to_image(language='en-US')
                
                elif command in ['hi-in', 'hi', 'hindi']:
                    self.process_speech_to_image(language='hi-IN')
                
                elif command in ['es-es', 'es', 'spanish']:
                    self.process_speech_to_image(language='es-ES')
                
                elif command in ['fr-fr', 'fr', 'french']:
                    self.process_speech_to_image(language='fr-FR')
                
                elif command in ['de-de', 'de', 'german']:
                    self.process_speech_to_image(language='de-DE')
                
                elif command in ['ja-jp', 'ja', 'japanese']:
                    self.process_speech_to_image(language='ja-JP')
                
                elif command in ['zh-cn', 'zh', 'mandarin']:
                    self.process_speech_to_image(language='zh-CN')
                
                elif command == 'list':
                    print("\nAvailable languages:")
                    languages = {
                        'en-US': 'English',
                        'hi-IN': 'Hindi',
                        'es-ES': 'Spanish',
                        'fr-FR': 'French',
                        'de-DE': 'German',
                        'ja-JP': 'Japanese',
                        'zh-CN': 'Mandarin'
                    }
                    for code, name in languages.items():
                        print(f"  {code}: {name}")
                
                else:
                    # Try as language code
                    if len(command) >= 2:
                        self.process_speech_to_image(language=command.upper())
                    else:
                        print("✗ Invalid command. Try 'en-US', 'history', or 'exit'")
            
            except KeyboardInterrupt:
                print("\n✓ Session interrupted. Saving history...")
                self.save_history()
                break
            except Exception as e:
                print(f"✗ Error: {e}")

def main():
    """Main function"""
    print("╔════════════════════════════════════════════════════════╗")
    print("║   Speech to Image Generation                           ║")
    print("╚════════════════════════════════════════════════════════╝\n")
    
    print("⚠ SETUP REQUIRED:")
    print("1. Install required packages:")
    print("   pip install SpeechRecognition requests pyaudio Pillow")
    print()
    print("2. Get API Keys (Optional):")
    print("   - MonsterAPI: https://www.monsterapi.ai/")
    print("   - Hugging Face: https://huggingface.co/")
    print()
    print("3. Set environment variables:")
    print('   set MONSTER_API_KEY="your-monster-api-key"')
    print('   set HF_API_TOKEN="your-huggingface-token"')
    print()
    print("="*60 + "\n")
    
    # Initialize
    generator = SpeechToImageGenerator()
    
    # Run interactive mode
    generator.run_interactive()

if __name__ == "__main__":
    main()
