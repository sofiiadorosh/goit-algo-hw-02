from time import sleep
from random import choice
from queue import Queue
from uuid import uuid4


class Request:
    def __init__(self, request_id):
        self.request_id = request_id

    def __str__(self):
        return f"Заявка #{str(self.request_id)[:8]}"


request_queue = Queue()


def generate_request():
    new_id = uuid4()
    new_request = Request(new_id)
    request_queue.put(new_request)
    print(f"📥 {new_request} додана до черги.")


def process_request():
    if not request_queue.empty():
        current_request = request_queue.get()
        print(f"⚙️ Обробка {current_request}...")
        sleep(0.5)
        print(f"✅ {current_request} успішно оброблена.")
    else:
        print("😴 Черга порожня, сервіс очікує на нові заявки...")


def main():
    print("🚀 Сервісний центр розпочав роботу. (Натисніть Ctrl+C для зупинки)")
    try:
        while True:
            if choice([True, False]):
                generate_request()

            process_request()

            sleep(1)
            print("-" * 50)

    except KeyboardInterrupt:
        print()
        print("🛑 Роботу сервісного центру завершено.")


if __name__ == "__main__":
    main()