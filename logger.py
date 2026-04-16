import logging
import os

def setup_logger():
    # Create logs directory if it doesn't exist
    log_dir = 'logs'
    if not os.path.exists(log_dir):
        os.makedirs(log_dir)

    logger = logging.getLogger('BinanceBot')
    
    # This prevents duplicate logs if setup_logger is called twice
    if logger.hasHandlers():
        logger.handlers.clear()
        
    logger.setLevel(logging.INFO)

    # 1. File Handler 
    # FIX: Added encoding='utf-8' to handle emojis and special characters
    log_file = os.path.join(log_dir, 'trade_history.log')
    file_handler = logging.FileHandler(log_file, encoding='utf-8')
    
    file_format = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
    file_handler.setFormatter(file_format)

    # 2. Console Handler (prints logs to terminal)
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(file_format)

    logger.addHandler(file_handler)
    logger.addHandler(console_handler)
    
    return logger

# Initialize it once
bot_logger = setup_logger()