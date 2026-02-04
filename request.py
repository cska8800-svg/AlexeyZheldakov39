import configuration
import requests

def create_order(order_body):

   """
    Отправляет запрос на создание нового заказа.

    :param order_body: тело запроса с данными заказа
    :return: объект Response с результатом создания заказа
    """
   return requests.post(
       configuration.URL_SERVICE + configuration.CREATE_ORDER,
       json=order_body)

def get_order_info_by_track(track_number):

    """
    Отправляет запрос на получение информации о заказе по трек-номеру.

    :param track_number: трек-номер заказа
    :return: объект Response с информацией о заказе
    """
    return requests.get(
        configuration.URL_SERVICE + configuration.ORDER_INFORMATION + str(track_number)
        )