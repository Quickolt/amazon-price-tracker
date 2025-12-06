"""
Лабораторная работа: Отслеживание цен на товары на Amazon
Python для кибербезопасности
"""

import requests
from bs4 import BeautifulSoup
import time
import json
from datetime import datetime

def get_product_price(url):
    """
    Получает цену товара с Amazon по указанному URL
    """
    try:
        # Заголовки для имитации браузера
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
            'Accept-Language': 'ru-RU,ru;q=0.9,en-US;q=0.8,en;q=0.7'
        }
        
        # Отправляем запрос к странице
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        
        # Парсим HTML
        soup = BeautifulSoup(response.content, 'html.parser')
        
        # Название товара (может потребоваться обновить селектор)
        title = soup.find('span', {'id': 'productTitle'})
        if title:
            title = title.get_text(strip=True)
        else:
            title = "Название не найдено"
        
        # Цена товара (может потребоваться обновить селектор)
        price = None
        
        # Пробуем разные селекторы для цены
        price_selectors = [
            'span.a-price-whole',
            'span.a-offscreen',
            '.a-price span[aria-hidden="true"]'
        ]
        
        for selector in price_selectors:
            price_element = soup.select_one(selector)
            if price_element:
                price = price_element.get_text(strip=True)
                break
        
        return {
            'title': title[:100],  # Обрезаем длинное название
            'price': price if price else "Цена не найдена",
            'url': url,
            'check_time': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            'status': 'success'
        }
        
    except Exception as e:
        return {
            'error': str(e),
            'url': url,
            'check_time': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            'status': 'error'
        }

def save_to_file(data, filename="price_history.json"):
    """
    Сохраняет данные в JSON файл
    """
    try:
        # Пытаемся загрузить существующие данные
        try:
            with open(filename, 'r', encoding='utf-8') as f:
                history = json.load(f)
        except FileNotFoundError:
            history = []
        
        # Добавляем новую запись
        history.append(data)
        
        # Сохраняем обратно
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(history, f, ensure_ascii=False, indent=2)
        
        print(f"✓ Данные сохранены в {filename}")
        
    except Exception as e:
        print(f"✗ Ошибка при сохранении: {e}")

def check_amazon_product():
    """
    Основная функция для проверки цены
    """
    print("=" * 50)
    print("ОТСЛЕЖИВАНИЕ ЦЕН НА AMAZON")
    print("=" * 50)
    
    # Пример URL товара (замените на нужный)
    product_url = input("Введите URL товара с Amazon (или нажмите Enter для использования примера): ")
    
    if not product_url.strip():
        # Пример URL (замените на актуальный)
        product_url = "https://www.amazon.com/dp/B08N5WRWNW"
        print(f"Используется пример URL: {product_url}")
    
    print(f"\nПроверяем товар...")
    print(f"URL: {product_url}")
    
    # Получаем информацию о товаре
    product_info = get_product_price(product_url)
    
    # Выводим результат
    print("\n" + "=" * 50)
    print("РЕЗУЛЬТАТ:")
    print("=" * 50)
    
    if product_info['status'] == 'success':
        print(f"📦 Товар: {product_info['title']}")
        print(f"💰 Цена: {product_info['price']}")
        print(f"🕒 Время проверки: {product_info['check_time']}")
        print(f"🔗 Ссылка: {product_info['url']}")
        
        # Сохраняем результат
        save_to_file(product_info)
        
    else:
        print(f"❌ Ошибка: {product_info.get('error', 'Неизвестная ошибка')}")
    
    print("\n" + "=" * 50)
    print("Примечание:")
    print("- Селекторы на Amazon могут меняться")
    print("- Для работы может потребоваться установка библиотек")
    print("- Используйте: pip install requests beautifulsoup4")
    print("=" * 50)

def show_history(filename="price_history.json"):
    """
    Показывает историю проверок
    """
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            history = json.load(f)
        
        print("\n📊 ИСТОРИЯ ПРОВЕРОК:")
        print("-" * 50)
        
        for i, record in enumerate(history[-5:], 1):  # Показываем последние 5 записей
            if record['status'] == 'success':
                print(f"{i}. {record['check_time']} - {record['title'][:50]}... - {record['price']}")
            else:
                print(f"{i}. {record['check_time']} - Ошибка: {record.get('error', 'N/A')}")
                
    except FileNotFoundError:
        print("История не найдена. Сначала выполните проверку цены.")

def main():
    """
    Главное меню
    """
    while True:
        print("\n" + "=" * 50)
        print("МЕНЮ:")
        print("1. Проверить цену товара")
        print("2. Показать историю")
        print("3. Выход")
        print("=" * 50)
        
        choice = input("Выберите действие (1-3): ")
        
        if choice == '1':
            check_amazon_product()
        elif choice == '2':
            show_history()
        elif choice == '3':
            print("До свидания!")
            break
        else:
            print("Неверный выбор. Попробуйте снова.")

if __name__ == "__main__":
    print("Установка зависимостей...")
    print("Если возникают ошибки, выполните в терминале:")
    print("pip install requests beautifulsoup4")
    
    # Проверяем зависимости
    try:
        import requests
        from bs4 import BeautifulSoup
        print("✓ Зависимости установлены")
    except ImportError as e:
        print(f"✗ Ошибка: {e}")
        print("Установите зависимости командой: pip install requests beautifulsoup4")
        exit(1)
    
    main()