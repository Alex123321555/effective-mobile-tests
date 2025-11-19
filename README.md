# Автоматизация тестирования сайта Effective Mobile

Этот проект содержит автоматизированные тесты для главной страницы [effective-mobile.ru](https://effective-mobile.ru) с использованием Python, Playwright и Allure для отчетов.

## Структура проекта

eff_project/
├── pages/                 # Page Object модели
│   ├── base_page.py      # Базовая страница
│   └── main_page.py      # Главная страница
├── tests/                # Тестовые сценарии
│   ├── conftest.py       # Фикстуры Pytest
│   └── test_main_page.py # Тесты главной страницы
├── utils/                # Вспомогательные утилиты
├── allure-results/       # Результаты Allure (генерируется)
├── .dockerignore         # Исключения для Docker
├── Dockerfile            # Конфигурация Docker
├── pytest.ini            # Конфигурация Pytest
├── requirements.txt      # Зависимости Python
└── README.md             # Документация
## Установка и запуск

### Предварительные требования

- Python 3.10
- Docker (опционально, для запуска в контейнере)

### Локальная установка

1. Клонируйте репозиторий:
	```bash
	git clone <repository-url>
	cd eff_project
2. Установите зависимости:
	pip install -r requirements.txt
3. Установите браузеры для Playwright:
	playwright install

Запуск тестов
Локальный запуск:
	pytest

Запуск в Docker:
	# Сборка и запуск
	docker build -t effective-mobile-tests .
	docker run --rm effective-mobile-tests

Тестовое покрытие:
test_navigation_elements_presence - проверка наличия элементов навигации

test_navigate_to_about - переход в раздел "О нас"

test_navigate_to_services - переход в раздел "Услуги"

test_navigate_to_contacts - переход в раздел "Контакты"

test_navigate_to_vacancies - переход в раздел "Вакансии"

test_navigate_to_reviews - переход в раздел "Отзывы"

Генерация отчетов Allure:
# Запуск тестов с генерацией отчетов
pytest --alluredir=./allure-results

# Просмотр отчетов
allure serve allure-results

# Или генерация HTML отчета
allure generate allure-results -o allure-report --clean

Технологии
Python 3.10 - язык программирования
Playwright - автоматизация браузеров
Pytest - фреймворк для тестирования
Allure - система отчетов
Docker - контейнеризация
Page Object Pattern - паттерн проектирования

Требования
Python 3.10+
Docker (опционально)
Allure CLI (для просмотра отчетов)

Особенности реализации
Использование паттерна Page Object для удобства поддержки
Фикстуры Pytest для управления браузером
Интеграция с Allure для детальных отчетов
Полная контейнеризация через Docker
Подробное логирование и обработка ошибок

