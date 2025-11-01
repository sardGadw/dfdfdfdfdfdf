import logging
import os
from telegram.ext import Application, MessageHandler, filters, CommandHandler
from bot.handlers import handle_documents, start_command, help_command
from config import config

# Настройка логирования
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO,
    handlers=[
        logging.FileHandler('bot.log', encoding='utf-8'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

def main():
    """Основная функция запуска бота"""
    try:
        if not config.TELEGRAM_TOKEN:
            raise ValueError("TELEGRAM_TOKEN не установлен в переменных окружения")
        
        logger.info("Запуск бота...")
        
        # Создаем приложение
        application = Application.builder().token(config.TELEGRAM_TOKEN).build()
        
        # Регистрируем обработчики
        application.add_handler(CommandHandler("start", start_command))
        application.add_handler(CommandHandler("help", help_command))
        application.add_handler(MessageHandler(
            filters.Document.ALL, 
            handle_documents
        ))
        
        # Запускаем бота
        logger.info("Бот успешно запущен")
        application.run_polling()
        
    except Exception as e:
        logger.error(f"Критическая ошибка при запуске бота: {e}")
        raise

if __name__ == '__main__':
    main()