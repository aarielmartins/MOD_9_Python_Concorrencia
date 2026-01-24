#-------------CODIGO DE VIEW SIMPLES--------------
#PERMITE USAR O TIMESLEEP
import time
# #PERMITE USAR O DJANGO PARA RETORNAR DADOS JSON
# from django.http import JsonResponse

# #CRIA A VIEW CHAMADA API QUE VAI RECEBER DADOS REQUEST (GET, POST, ETC)
# def api(request):
#     time.sleep(1)
#     #CRIA UM DICIONARIO PYTHON QUE SERA CONVERTIDO PARA JSON
#     payload = {"message": "Hello from Crowdbotics!"}

#     #VERIFICA SE EXISTE UM TASK_ID, CASO EXISTA ADICIONA AO DICIONARIO
#     if "task_id" in request.GET:
#         payload["task_id"] = request.GET["task_id"]
#     return JsonResponse(payload)

#---------CODIGO DE VIEW ASSINCRONA--------------
#BIBLIOTECA DE VIEW ASSINCRONA
import asyncio
#TIPO UM REQUEST MAS SUPORTA ASSINCRONA
import httpx
#RESPONDE NORMAL DO DJNGO
from django.http import HttpResponse

#FUNCAO ASSINCRONA
async def http_call_async():
    #CONTA DE 1 A 5, ESPERA 1S ENTRE CADA NUMERO
    for num in range(1, 6):
        #AWAIT N TRAVA O SERVIDOR, DIFERENTE DO TIME.SLEEP
        await asyncio.sleep(1)
        print(num)
    async with httpx.AsyncClient() as client:
        r = await client.get("https://httpbin.org")
        print(r)

def http_call_sync():
    for num in range(1, 6):
        time.sleep(1)
        print(num)
    
    r = httpx.get("https://httpbin.org/")
    print(r)

async def async_view(request):
    loop = asyncio.get_event_loop()
    #CHAMA A FUNCAO NO ASSINC
    loop.create_task(http_call_async())
    return HttpResponse("Non-blocking HTTP request")

def sync_view(request):
    http_call_sync()
    return HttpResponse("BLocking HTTP request")