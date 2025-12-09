from django.shortcuts import render
import json
from django.http import HttpResponse
from django.views.decorators.csrf import csrf_exempt
import requests


VERIFY_TOKEN = "test123"
ACCESS_TOKEN = "EAAdHeNebZCwQBQFXEXprfkGAlJcIZA4JbL7v6spQcKIpTVByt7uhkSpzfTYy0fFuKeINWkBPbR2h9E6N0lXfciUA3YUKshNsrDiVdzxhq2fO6heQkCfc5H6pO5ERdf4DZAGjdkfQFbLfKXNOB7xjhU6pAlexA5owMyWlV8B5NEu0YAsZANKiBmtWLEudqh4PtQZDZD"
PHONE_NUMBER_ID = "829186110285703"




@csrf_exempt
def whatsapp_webhook(request):

    if request.method == "GET":
        token = request.GET.get("hub.verify_token")
        challenge = request.GET.get("hub.challenge")

        if token == VERIFY_TOKEN:
            return HttpResponse(challenge)
        return HttpResponse("Wrong token", status=403)

    if request.method == "POST":
        data = json.loads(request.body.decode("utf-8"))

        try:
            sender = data["entry"][0]["changes"][0]["value"]["messages"][0]["from"]
            message_id = data["entry"][0]["changes"][0]["value"]["messages"][0]["id"]
        except:
            return HttpResponse("OK", status=200)

        url = f"https://graph.facebook.com/v19.0/{PHONE_NUMBER_ID}/messages"
        headers = {
            "Authorization": f"Bearer {ACCESS_TOKEN}",
            "Content-Type": "application/json"
        }

        messages = [

            {
                "messaging_product": "whatsapp",
                "to": sender,
                "type": "text",
                "text": {"body": "Text message ✅"}
            },

            {
                "messaging_product": "whatsapp",
                "to": sender,
                "type": "image",
                "image": {"link": "https://upload.wikimedia.org/wikipedia/commons/3/3f/Fronalpstock_big.jpg"}
            },

            {
                "messaging_product": "whatsapp",
                "to": sender,
                "type": "audio",
                "audio": {"link": "https://www.soundhelix.com/examples/mp3/SoundHelix-Song-1.mp3"}
            },

            {
                "messaging_product": "whatsapp",
                "to": sender,
                "type": "video",
                "video": {"link": "https://www.w3schools.com/html/mov_bbb.mp4"}
            },

            {
                "messaging_product": "whatsapp",
                "to": sender,
                "type": "document",
                "document": {"link": "https://www.w3.org/WAI/ER/tests/xhtml/testfiles/resources/pdf/dummy.pdf", "filename": "demo.pdf"}
            },

            {
                "messaging_product": "whatsapp",
                "to": sender,
                "type": "sticker",
                "sticker": {"link": "https://i.imgur.com/4M34hi2.png"}
            },

            {
                "messaging_product": "whatsapp",
                "to": sender,
                "type": "location",
                "location": {"latitude": 17.385044, "longitude": 78.486671, "name": "Hyderabad", "address": "Telangana"}
            },

            {
                "messaging_product": "whatsapp",
                "to": sender,
                "type": "contacts",
                "contacts": [{"name": {"formatted_name": "Support", "first_name": "Support"}, "phones": [{"phone": "9999999999", "wa_id": "9999999999"}]}]
            },

            {
                "messaging_product": "whatsapp",
                "to": sender,
                "type": "interactive",
                "interactive": {"type": "poll", "body": {"text": "Which feature?"}, "action": {"options": [{"title": "Text"}, {"title": "Media"}]}}
            },

            {
                "messaging_product": "whatsapp",
                "to": sender,
                "type": "template",
                "template": {"name": "hello_world", "language": {"code": "en_US"}}
            },

            {
                "messaging_product": "whatsapp",
                "to": sender,
                "type": "reaction",
                "reaction": {"message_id": message_id, "emoji": "🔥"}
            },

            {
                "messaging_product": "whatsapp",
                "to": sender,
                "type": "product",
                "product": {"catalog_id": "YOUR_CATALOG_ID", "product_retailer_id": "YOUR_PRODUCT_ID"}
            },

            {
                "messaging_product": "whatsapp",
                "to": sender,
                "type": "catalog",
                "catalog": {"catalog_id": "YOUR_CATALOG_ID"}
            }

        ]

        for msg in messages:
            requests.post(url, headers=headers, json=msg)

        return HttpResponse("OK", status=200)

def send_type_message(to, msg_type):

    url = f"https://graph.facebook.com/v24.0/{PHONE_NUMBER_ID}/messages"

    headers = {
        "Authorization": f"Bearer {ACCESS_TOKEN}",
        "Content-Type": "application/json"
    }

    

