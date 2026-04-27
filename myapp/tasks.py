
from celery import shared_task
from time import sleep

@shared_task
def my_task(ism):
    print(f"task boshlandi", ism)
    sleep(5)
    print(f"yangi task tushdi", ism)
