from faker import Faker
import random
import time
from logger import logger

fake = Faker()

levels = ["info", "warning", "error", "debug"]

def generate_log():

    level = random.choice(levels)

    message = f"{fake.http_method()} {fake.uri()}"

    if level == "error":
        logger.error(message)

    elif level == "warning":
        logger.warning(message)

    elif level == "debug":
        logger.debug(message)

    else:
        logger.info(message)


def start_generator():

    print("Flask fake log generator started")

    while True:

        generate_log()

        time.sleep(1)


if __name__ == "__main__":
    start_generator()