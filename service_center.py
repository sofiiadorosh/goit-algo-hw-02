from time import sleep
from random import choice
from queue import Queue
from uuid import uuid4


class Request:
    def __init__(self, request_id):
        self.request_id = request_id

    def __str__(self):
        return f"Заявка #{str(self.request_id)[:8]}"


class ServiceCenter:
    def __init__(self):
        self.request_queue = Queue()

    def generate_request(self):
        new_id = uuid4()
        new_request = Request(new_id)
        self.request_queue.put(new_request)
        print(f"📥 {new_request} додана до черги.")

    def process_request(self):
        if not self.request_queue.empty():
            current_request = self.request_queue.get()
            print(f"⚙️ Обробка {current_request}...")
            sleep(0.5)
            print(f"✅ {current_request} успішно оброблена.")
        else:
            print("😴 Черга порожня, сервіс очікує на нові заявки...")


def main():
    center = ServiceCenter()
    print("🚀 Сервісний центр розпочав роботу. (Натисніть Ctrl+C для зупинки)")

    try:
        while True:
            if choice([True, False]):
                center.generate_request()

            center.process_request()

            sleep(1)
            print("-" * 50)

    except KeyboardInterrupt:
        print()
        print("🛑 Роботу сервісного центру завершено.")


if __name__ == "__main__":
    main()