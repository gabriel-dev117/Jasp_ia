import pyttsx3
import threading
import queue

class TextToSpeech:
    def __init__(self, rate=150, volume=0.9):
        """Inicializa síntese de voz offline"""
        self.engine = pyttsx3.init()
        self.engine.setProperty('rate', rate)  # Velocidade
        self.engine.setProperty('volume', volume)  # Volume
        
        # Escolher voz português
        voices = self.engine.getProperty('voices')
        for voice in voices:
            if 'portuguese' in voice.languages or 'pt' in voice.languages:
                self.engine.setProperty('voice', voice.id)
                break
        
        # Fila para processamento assíncrono
        self.speak_queue = queue.Queue()
        self.worker_thread = threading.Thread(target=self._worker, daemon=True)
        self.worker_thread.start()
    
    def stop_speaking(self):
            """Interrompe a fala atual e limpa a fila"""
            # Limpa todas as falas que estão aguardando
            with self.speak_queue.mutex:
                self.speak_queue.queue.clear()
            
            # Para a fala atual no motor
            self.engine.stop()

    def speak(self, text):
        """Faz o JARVIS falar (não-bloqueante)"""
        self.speak_queue.put(text)
    
    def speak_blocking(self, text):
        """Faz o JARVIS falar (bloqueante - espera terminar)"""
        self.engine.say(text)
        self.engine.runAndWait()
    
    def _worker(self):
        """Thread de fundo para falar"""
        while True:
            try:
                text = self.speak_queue.get(timeout=1)
                if text is None:
                    break
                self.speak_blocking(text)
            except queue.Empty:
                pass
    
    def list_voices(self):
        """Lista vozes disponíveis"""
        voices = self.engine.getProperty('voices')
        for i, voice in enumerate(voices):
            print(f"{i}: {voice.name} ({voice.languages})")

# Uso
if __name__ == "__main__":
    tts = TextToSpeech()
    
    test_texts = [
        "Olá! Eu sou JARVIS, seu assistente de laboratório.",
        "Estou pronto para ajudar com programação e eletrônica!",
        "Como posso ajudá-lo?"
    ]
    
    for text in test_texts:
        print(f"JARVIS: {text}")
        tts.speak_blocking(text)


""" Adicionada a função stop_speaking para que seja possível interromper
    a fala dele e limpar a fila de falas """