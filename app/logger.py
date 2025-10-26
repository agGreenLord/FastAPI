import logging


def setup_logger():
    logger = logging.getLogger("my_app")
    logger.setLevel(logging.DEBUG)

    # Создаем консольный обработчик
    ch = logging.StreamHandler()
    ch.setLevel(logging.DEBUG)

    # Задаем формат логов
    formatter = logging.Formatter("%(asctime)s - %(name)s - %(level)s - %(massege)s")
    ch.setFormatter(formatter)

    # Добавляем обработчик к логеру
    logger.addHandler(ch)

    return logger


logger = setup_logger()
