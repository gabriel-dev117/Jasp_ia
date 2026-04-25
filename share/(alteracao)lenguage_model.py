import requests
import json


class LocalLLM:
    def __init__(self, ollama_url="http://localhost:11434", model="mistral"):
        self.url = ollama_url
        self.model = model
        self.conversation_history = []
        self.system_prompt = """Você é JARVIS, um assistente de laboratório de programação e eletrônica.
        Você é útil, educado e especializado em Python, IoT, Arduino e desenvolvimento de software.
        Respostas devem ser concisas e práticas. Seja amigável e entusiasta!"""
    
    def process_message(self, user_input):
        """Processa mensagem do usuário e gera resposta"""
        # Adicionar histórico
        self.conversation_history.append({
            "role": "user",
            "content": user_input
        })

        if len(self.conversation_history) > 10:
            self.conversation_history = self.conversation_history[-10:]
        
        # Preparar contexto
        messages = [{"role": "system", "content": self.system_prompt}]
        messages.extend(self.conversation_history[-6:])  # Últimas 3 trocas
        
        try:
            response = requests.post(
                f"{self.url}/api/chat",
                json={
                    "model": self.model,
                    "messages": messages,
                    "stream": False,
                    "temperature": 0.7,
                },
                timeout=30
            )
            
            if response.status_code == 200:
                result = response.json()
                assistant_message = result["message"]["content"]
                
                # Adicionar resposta ao histórico
                self.conversation_history.append({
                    "role": "assistant",
                    "content": assistant_message
                })
                
                return assistant_message
            else:
                return "Desculpe, não consegui processar sua solicitação."
        
        except Exception as e:
            print(f"Erro ao conectar com LLM: {e}")
            return "Erro na comunicação com o modelo."
    
    def clear_history(self):
        """Limpa histórico de conversa"""
        self.conversation_history = []

# Uso
if __name__ == "__main__":
    llm = LocalLLM()
    
    test_messages = [
        "Qual é a melhor forma de ler um sensor com Arduino?",
        "Como integrar Python com Arduino?",
        "Me explique sobre GPIO"
    ]
    
    for msg in test_messages:
        print(f"\n👤 Usuário: {msg}")
        response = llm.process_message(msg)
        print(f"🤖 JARVIS: {response}")


""" Apesar de limitar o envio de mensagens para 6, na API, mas a lista
    self.conversation_history não parava de crescer, o que estava consumindo a RAM. 
    Adicionando (if len(self.conversation_history) > 10:
                self.conversation_history = self.conversation_history[-10:])
    na funçao process_message
    """