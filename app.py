from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# --- Chatbot Logic (50 Q&A about Apple Inc.) ---
def chatbot_response(user_input):
    user_input = user_input.lower()

    responses = {
        "iphone": "The iPhone is Apple's flagship smartphone known for iOS, performance, and camera quality.",
        "iphone 15": "The iPhone 15 features the A17 Pro chip, Dynamic Island, and a USB-C port.",
        "macbook": "The MacBook lineup includes Air and Pro models, powered by Apple's M-series chips.",
        "macbook air": "The MacBook Air is a thin, light laptop perfect for everyday tasks.",
        "macbook pro": "The MacBook Pro offers high performance for professionals with M2/M3 chips.",
        "ipad": "The iPad is a powerful tablet for creativity, entertainment, and productivity.",
        "ipad pro": "The iPad Pro supports the Apple Pencil and features the M2 chip and ProMotion display.",
        "apple watch": "Apple Watch is a smartwatch for health tracking and fitness monitoring.",
        "airpods": "AirPods are wireless earbuds with seamless connectivity and great sound.",
        "airpods pro": "AirPods Pro feature noise cancellation and a comfortable in-ear design.",
        "apple vision pro": "Apple Vision Pro is a mixed-reality headset for immersive 3D experiences.",
        "apple tv": "Apple TV offers 4K streaming and access to Apple TV+ shows and movies.",
        "apple music": "Apple Music is a streaming service with over 100 million songs and curated playlists.",
        "apple pay": "Apple Pay lets you make secure payments using your Apple devices.",
        "apple arcade": "Apple Arcade is a gaming subscription with ad-free, high-quality games.",
        "apple news": "Apple News provides curated and personalized news from trusted sources.",
        "apple care": "AppleCare extends warranty and service support for Apple devices.",
        "apple store": "The Apple Store is where you can buy Apple products and get technical support.",
        "apple id": "Your Apple ID is used to access all Apple services like iCloud and the App Store.",
        "icloud": "iCloud stores your data securely and syncs it across Apple devices.",
        "safari": "Safari is Apple’s fast and privacy-focused web browser.",
        "siri": "Siri is Apple's voice assistant for answering questions and controlling devices.",
        "macos": "macOS is the operating system for Mac computers, known for stability and design.",
        "ios": "iOS is the operating system for iPhone, offering performance and security.",
        "ipados": "iPadOS is designed specifically for iPads with multitasking and Apple Pencil support.",
        "watchos": "watchOS powers the Apple Watch with fitness and health tracking features.",
        "tvOS": "tvOS runs on Apple TV and supports streaming, apps, and games.",
        "founder": "Apple Inc. was founded by Steve Jobs, Steve Wozniak, and Ronald Wayne in 1976.",
        "ceo": "Tim Cook is the current CEO of Apple Inc.",
        "headquarters": "Apple’s headquarters is located in Cupertino, California, at Apple Park.",
        "apple park": "Apple Park is Apple’s futuristic campus, designed as a circular 'spaceship' building.",
        "steve jobs": "Steve Jobs was the visionary co-founder of Apple and key to products like the iPhone and iMac.",
        "steve wozniak": "Steve Wozniak was the engineer who built the first Apple computer.",
        "apple logo": "The Apple logo symbolizes innovation and simplicity; it was designed by Rob Janoff.",
        "first product": "Apple's first product was the Apple I computer in 1976.",
        "apple i": "The Apple I was a single-board computer sold as a DIY kit in 1976.",
        "apple ii": "The Apple II was one of the first successful personal computers, launched in 1977.",
        "imac": "The iMac is an all-in-one desktop computer known for its sleek design and performance.",
        "mac mini": "Mac Mini is a compact desktop computer suitable for home and office use.",
        "apple silicon": "Apple Silicon refers to Apple's custom M-series chips that replaced Intel processors.",
        "m1 chip": "The M1 chip was Apple’s first ARM-based processor, delivering high performance with low power.",
        "m2 chip": "The M2 chip is faster and more efficient than M1, used in MacBook Air and Pro.",
        "apple event": "Apple Events showcase new products like iPhones, Macs, and software updates.",
        "apple ecosystem": "Apple’s ecosystem connects all devices through iCloud, Apple ID, and seamless integration.",
        "apple pencil": "The Apple Pencil is a stylus for iPad used for drawing and writing.",
        "apple fitness+": "Apple Fitness+ is a workout subscription integrated with Apple Watch.",
        "apple carplay": "CarPlay connects your iPhone to your car for navigation, calls, and music.",
        "apple history": "Apple was founded in 1976 and revolutionized technology with the iPhone and Mac.",
        "apple stock": "Apple is traded on NASDAQ under the ticker symbol AAPL.",
        "who are you": "I'm an Apple Inc. Product Chatbot built using Flask!"
    }

    # Match question keywords
    for key, value in responses.items():
        if key in user_input:
            return value

    return "I'm not sure about that. Try asking about iPhone, MacBook, iPad, or Apple services."

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/get", methods=["POST"])
def get_bot_response():
    user_input = request.form["msg"]
    response = chatbot_response(user_input)
    return jsonify({"response": response})

if __name__ == "__main__":
    app.run(debug=True)
