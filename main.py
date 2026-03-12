import os
from groq import Groq
from dotenv import load_dotenv

# 1. Загружаем переменные из .env
load_dotenv()

class LogAnalyst:
    def __init__(self):
        # Проверка ключа
        api_key = os.getenv("GROQ_API_KEY")
        
        if not api_key:
            print("--- ДИАГНОСТИКА ---")
            print(f"Текущая папка: {os.getcwd()}")
            print(f"Файлы в папке: {os.listdir()}")
            raise ValueError("Ошибка: GROQ_API_KEY не найден в файле .env или файл не сохранен!")
        
        self.client = Groq(api_key=api_key)

    def analyze_text(self, text):
        try:
            print("\n[ИИ]: Связываюсь с сервером Groq...")
            completion = self.client.chat.completions.create(
                model="llama-3.1-8b-instant",
                messages=[
                    {"role": "system", "content": "Ты технический эксперт. Проанализируй текст и выдели 3 главных мысли на русском языке."},
                    {"role": "user", "content": text}
                ],
                temperature=0.3
            )
            return completion.choices[0].message.content
        except Exception as e:
            return f"Произошла ошибка при запросе: {e}"

def main():
    try:
        analyst = LogAnalyst()
        
        print("\n" + "="*30)
        print("--- Smart Log Analyst v1.0 ---")
        print("="*30)
        
        print("\nВведите текст для анализа (или напишите 'exit' для выхода):")
        
        while True:
            user_input = input("\nВы: ").strip()
            
            if not user_input:
                continue
            if user_input.lower() in ['exit', 'quit', 'выход']:
                print("Программа завершена.")
                break

            # Если введен путь к файлу, читаем его
            if os.path.exists(user_input) and os.path.isfile(user_input):
                with open(user_input, 'r', encoding='utf-8') as file:
                    content = file.read()
            else:
                content = user_input

            result = analyst.analyze_text(content)
            print(f"\n📝 ОТЧЕТ АНАЛИТИКА:\n{result}")
            print("\n" + "-"*30)

    except Exception as e:
        print(f"\nКритическая ошибка: {e}")

if __name__ == "__main__":
    main()