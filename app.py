import re
from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  # Allows the website to communicate with the backend
# ========== HOTEL ROOM PRICES ==========

ROOM_PRICES = {
    "standard": 50000,
    "deluxe": 80000,
    "presidential": 150000
}
# ========== HOTEL INFORMATION ==========

HOTEL_INFO = {
    "name": "Sunrise Hotel",

    "facilities": [
        "Swimming pool",
        "Free Wi-Fi",
        "Restaurant",
        "Gym",
        "Conference room",
        "24-hour room service"
    ],

    "check_in": "2:00 PM",
    "check_out": "12:00 PM",

    "location": "Calabar-Itu Highway",
    "address": "Calabar-Itu Highway, Enen Mkprong Street, Uyo",
    "email": "actiiiiiiiiiiive2047@gmail.com",
    "phone": "09038635349",

    "restaurant": {
        "available": True,
        "breakfast": True,
        "room_service": True,
        "opening_time": "7:00 AM",
        "closing_time": "10:00 PM"},

    "menu": {
        "food": [
            "Afang soup",
            "Egusi soup",
            "Edikang Ikong",
            "Oha soup",
            "Okra soup",
            "Jollof rice",
            "Fried rice",
            "White rice and stew",
            "Coconut rice",
            "Spaghetti",
            "Grilled chicken",
            "Fried fish",
            "Beef",
            "Fried plantain",
            "Chips"
        ],
        "drinks": [
            "Chilled Cassava Elixir (Chilled Garri)",
            "Fresh fruit juice",
            "Zobo",
            "Bottled water",
            "Soft drinks",
            "Tea",
            "Coffee"
        ]
    }
    
}

# ========== GREETING RECOGNITION ==========

GREETING_PATTERN = re.compile(
    r"\b(?:"
    r"hi+|hello+|hey+|heya|hiya|howdy|yo+|sup|"
    r"greetings|"
    r"good\s+(?:day|morning|afternoon|evening)|"
    r"morning|afternoon|evening|"
    r"what'?s\s+up|wassup|what\s+is\s+up|"
    r"how\s+are\s+you|how\s+are\s+you\s+doing|"
    r"how\s+have\s+you\s+been|"
    r"how'?s\s+it\s+going|how\s+is\s+it\s+going|"
    r"how\s+are\s+things|"
    r"nice\s+to\s+meet\s+you|"
    r"pleased\s+to\s+meet\s+you|"
    r"long\s+time\s+no\s+see|"
    r"how\s+far|how\s+you\s+dey|"
    r"how\s+body|wetin\s+dey"
    r")\b",
    re.IGNORECASE
)


def is_greeting(text):
    # Only short messages count as greetings
    # This prevents a greeting from overriding a longer hotel question
    return len(text.split()) <= 6 and bool(GREETING_PATTERN.search(text))
# ========== ROOM ENQUIRY RECOGNITION ==========

ROOM_ENQUIRY_PATTERN = re.compile(
    r"\b(?:"
    r"what\s+(?:types?|kinds?|categories)\s+of\s+rooms?"
    r"|what\s+rooms?\s+do\s+you\s+have"
    r"|which\s+rooms?\s+do\s+you\s+offer"
    r"|tell\s+me\s+about\s+your\s+rooms?"
    r"|what\s+accommodation\s+do\s+you\s+offer"
    r"|room\s+types?"
    r")\b"
)
# ========== SPECIFIC ROOM CATEGORY RECOGNITION ==========

ROOM_CATEGORY_PATTERN = re.compile(
    r"\b(?:standard|deluxe|presidential)\b"
)


def get_room_category(text):
    match = ROOM_CATEGORY_PATTERN.search(text)

    if match:
        return match.group()

    return None
# ========== ROOM PRICE LOOKUP ==========

def get_room_price(category):
    return ROOM_PRICES.get(category)
# ========== HOTEL FACILITIES ==========

def get_hotel_facilities():
    return ", ".join(HOTEL_INFO["facilities"])
# ========== HOTEL CONTACT INFORMATION ==========

def get_hotel_location():
    return HOTEL_INFO["location"]

def get_hotel_address():
    return HOTEL_INFO["address"]

def get_hotel_email():
    return HOTEL_INFO["email"]

def get_hotel_phone():
    return HOTEL_INFO["phone"]
# ========== RESTAURANT INFORMATION ==========

def get_restaurant_info():
    return HOTEL_INFO["restaurant"]
# ========== FOOD MENU RETRIEVAL ==========

def get_hotel_menu():
    return HOTEL_INFO["menu"]

# ========== CHECK-IN AND CHECK-OUT ==========

def is_check_in_question(message):
    return "check in" in message or "check-in" in message

def is_check_out_question(message):
    return "check out" in message or "check-out" in message

def is_room_enquiry(text):
    return bool(ROOM_ENQUIRY_PATTERN.search(text))


# ========== HOME ROUTE ==========

@app.route("/")
def home():
    return "Sunrise Hotel AI Backend is working!"


# ========== CHAT API ==========

@app.route("/api/chat", methods=["POST"])
def chat():
    data = request.get_json(silent=True) or {}
    message = data.get("message", "").lower().strip()

    # 1. GREETING
    if is_greeting(message):
        reply = "Hello! Welcome to Sunrise Hotel. How can I help you?"

    # 2. ROOM PRICE ENQUIRY
    elif "price" in message or "cost" in message or "how much" in message:
        category = get_room_category(message)
        if category:
            price = get_room_price(category)
            reply = f"The {category.title()} room costs ₦{price:,} per night."
        else:
            reply = "Which room category would you like to know the price for?"

    # 3. GENERAL ROOM ENQUIRY
    elif is_room_enquiry(message):
        reply = "We offer Standard, Deluxe and Presidential rooms."

    # HOTEL CHECK-IN
    elif is_check_in_question(message):
        reply = f"Our check-in time is {HOTEL_INFO['check_in']}."

# HOTEL CHECK-OUT
    elif is_check_out_question(message):
        reply = f"Our check-out time is {HOTEL_INFO['check_out']}."

# ========== RESTAURANT INFORMATION ==========

    elif "breakfast" in message:
        restaurant = get_restaurant_info()

        if restaurant["breakfast"]:
            reply = "Yes! Our hotel offers breakfast."
        else:
            reply = "Sorry, breakfast is not currently available."

    elif "room service" in message:
        restaurant = get_restaurant_info()

        if restaurant["room_service"]:
            reply = "Yes! We offer room service."
        else:
            reply = "Sorry, room service is not currently available."

    elif "restaurant" in message:
        restaurant = get_restaurant_info()

        if restaurant["available"]:
            reply = (
                f"Yes! Our hotel has a restaurant. "
                f"It operates from {restaurant['opening_time']} "
                f"to {restaurant['closing_time']}."
            )
        else:
            reply = "Sorry, our restaurant is currently unavailable."
    # ========== FOOD MENU RESPONSES ==========

    elif "menu" in message or "food" in message or "meals" in message:
        menu = get_hotel_menu()
        reply = (
            "Our hotel food menu includes: "
            + ", ".join(menu["food"])
            + "."
        )

    elif "drink" in message or "beverage" in message:
        menu = get_hotel_menu()
        reply = (
            "Our available drinks include: "
            + ", ".join(menu["drinks"])
            + "."
        )

    # HOTEL LOCATION AND CONTACT INFORMATION
    elif any(word in message for word in [
    "location", "located", "address", "where is your hotel"
]):
        reply = f"Our hotel is located at {get_hotel_address()}."

    elif "email" in message:
        reply = f"You can email us at {get_hotel_email()}."

    elif "phone" in message or "telephone" in message or "call" in message:
        reply = f"You can reach us by phone at {get_hotel_phone()}."

    elif "contact" in message:
        reply = (
        f"You can contact Sunrise Hotel by phone at "
        f"{get_hotel_phone()} or email us at {get_hotel_email()}."
    )

    # 4. HOTEL FACILITIES, AMENITIES AND SERVICES
    elif any(word in message for word in [
        "facilities",
        "amenities",
        "services",
        "swimming pool",
        "wifi",
        "wi-fi",
        "restaurant",
        "gym",
        "conference room",
        "room service"
        "facilities",
        "facility",
        "amenity",
        "service",
    ]):

        if "amenities" in message:
            reply = f"Our hotel amenities include: {get_hotel_facilities()}."

        elif "services" in message:
            reply = f"Our hotel services include: {get_hotel_facilities()}."

        else:
            reply = f"Our hotel facilities include: {get_hotel_facilities()}."

    # 5. SPECIFIC ROOM CATEGORY
    elif get_room_category(message):
        category = get_room_category(message)
        reply = f"Yes! We offer {category.title()} rooms at Sunrise Hotel."

    # 6. UNKNOWN QUESTIONS
    else:
        reply = "I'm sorry, I don't have that information yet."

    return jsonify({"reply": reply})


# ========== START SERVER ==========

if __name__ == "__main__":
    app.run(debug=True)