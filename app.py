import os
from flask import Flask, request, jsonify, render_template
from openai import OpenAI

# --- 1. INITIALIZATION ---
app = Flask(__name__)

API_KEY = os.environ.get("OPENROUTER_API_KEY")

if not API_KEY:
    print("WARNING: API Key is not set.")
    client = None
else:
    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=API_KEY
    )
    print("OpenRouter client initialized successfully.")

# --- 2. EXPANDED PRE-DEFINED KNOWLEDGE ---
# The information is formatted using Markdown for clear presentation.

ADMISSIONS_INFO = """
### Chandigarh University Admission Process

Getting into CU involves a few key steps. The primary method is through the university's own entrance test.

1.  **Apply for CUCET:** The first step for most courses is to register and appear for the **CUCET (Chandigarh University Common Entrance Test)**. You can apply online on the official admissions website.
2.  **Receive Score & Rank:** After the test, you will get a score and a rank. This is crucial for both admission and scholarships.
3.  **Online Counseling:** Based on your rank, you will participate in online counseling where you can select your preferred course and lock your choice.
4.  **Document Verification:** You will need to upload required documents like your 10th and 12th-grade mark sheets, identity proof, and photographs.
5.  **Fee Payment:** Once your seat is allocated, you must pay the semester fee to confirm your admission.

**Note:** For some courses like B.Tech, scores from national tests like JEE Main are also considered.
"""

LIBRARY_INFO = """
### Knowledge Resource Centre (Library)

CU has a large network of 16 libraries across the campus. The **Central Library is located in Block D6**.

**Key Features:**
*   **Timings:** The libraries are generally open from 8:00 AM to 8:00 PM on weekdays. Timings may vary during exams.
*   **Vast Collection:** Access to over 142,000 printed books and 244,000 e-books.
*   **Digital Resources:** Students get access to various e-journals, databases (like IEEE, Scopus), and research papers through the library portal.
*   **Facilities:** The libraries are fully Wi-Fi enabled and have quiet reading halls, discussion rooms, and computer terminals.
*   **Self-Service:** You can issue and return books yourself using the RFID kiosks.
"""

CLUBS_INFO = """
### Student Clubs and Societies

Joining a club is the best way to get involved in campus life. CU has over 100 student-run clubs.

**How to Join:**
*   Most clubs conduct **recruitment drives and auditions** at the beginning of each academic year (around August/September).
*   Look for posters on campus and follow the clubs' social media pages for announcements.
*   You can also visit the **Department of Student Welfare (DSW)** for information.

**Types of Clubs:**
*   **Technical:** IEEE Student Branch, Google Developer Student Clubs (GDSC), ASME, Computer Society of India (CSI).
*   **Cultural:** The Gravity (Dance), Rangmanch (Drama), The Vibes (Music), Abhivyakti (Literary), Fine Arts Club.
*   **Social & Leadership:** Rotaract Club, Enactus, CU-AID (for social work).
*   **Entrepreneurship:** The CU Entrepreneurship Club (CUEC) helps students with startup ideas.
"""

HOSTEL_INFO = """
### Hostel and Accommodation Details

CU provides on-campus hostel facilities for both boys and girls with a focus on safety and comfort.

**Room Details:**
*   **Types:** You can choose from 1, 2, 3, 4, or 5-seater rooms.
*   **Options:** Both **AC and Non-AC** rooms are available.
*   **Furnishing:** Each student gets a bed, mattress, study table, chair, and an almirah.

**Facilities & Services:**
*   **Mess:** The mess serves 4 meals a day (breakfast, lunch, evening snacks, dinner) with a varied menu. Both vegetarian and non-vegetarian options are available. Mess charges are separate from hostel fees.
*   **Laundry:** Professional laundry services with automatic machines are available for a yearly fee.
*   **Grocery:** **Tuck shops** are located within the hostel complexes for daily necessities like snacks, stationery, and toiletries.
*   **Other Amenities:** 24/7 Wi-Fi, power backup, common rooms with TV, fully-equipped gym, and reading rooms.
"""

PLACEMENTS_INFO = """
### Placements and Career Services

Chandigarh University is well-known for its excellent placement record. The university has a dedicated Department of Career Planning and Development.

**Placement Highlights:**
*   **Highest Packages:** The highest international package offered has been over **₹1.7 Crore**, and the highest domestic package is over **₹54 LPA**.
*   **Companies Visited:** Over 900 top multinational companies recruit from CU, including:
    *   **Top Tech:** Microsoft, Amazon, Google, IBM, Atlassian, SAP Labs.
    *   **Top Management:** Deloitte, Ernst & Young, Goldman Sachs, American Express.
*   **Placement Drives:** The university conducts extensive training programs and placement drives throughout the final year to prepare students for interviews.
"""

# --- 3. DEFINE THE CHATBOT LOGIC ---
def ask_general_ai(user_query):
    """Asks the general purpose AI model via OpenRouter."""
    if not client:
        return "Chatbot is not configured. The API key is missing."
    try:
        response = client.chat.completions.create(
            model="deepseek/deepseek-chat", 
            messages=[
                {"role": "system", "content": "You are a helpful and friendly university assistant for Chandigarh University. Provide clear, well-formatted answers using Markdown."},
                {"role": "user", "content": user_query}
            ],
            temperature=0.7,
        )
        return response.choices[0].message.content
    except Exception as e:
        print(f"An error occurred with the OpenRouter API: {e}")
        return "I'm having trouble connecting to my advanced knowledge circuits right now."

# --- 4. CREATE THE WEB API AND FRONTEND ---
@app.route('/')
def home():
    """Renders the chat interface."""
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    """Handles the main chat logic."""
    user_message = request.json.get('message')
    if not user_message:
        return jsonify({"response": "Please enter a message."})

    user_message_lower = user_message.lower()
    
    # Updated keywords to trigger the new, detailed information
    creator_keywords = ["who made you", "creator", "developer", "who created you"]
    admissions_keywords = ["admission", "apply", "cucet", "get into cu"]
    library_keywords = ["library", "where is the library", "knowledge resource", "books"]
    clubs_keywords = ["club", "join a club", "societies", "extra curricular", "student life"]
    hostel_keywords = ["hostel", "mess", "laundry", "accommodation", "room fees"]
    placements_keywords = ["placement", "jobs", "career", "salary", "companies"]
    
    response = ""
    if any(keyword in user_message_lower for keyword in creator_keywords):
        response = "I was created by Shubham, Aditya, Suhani, and Ruhani, with the great contribution of Shubham."
    elif any(keyword in user_message_lower for keyword in admissions_keywords):
        response = ADMISSIONS_INFO
    elif any(keyword in user_message_lower for keyword in library_keywords):
        response = LIBRARY_INFO
    elif any(keyword in user_message_lower for keyword in clubs_keywords):
        response = CLUBS_INFO
    elif any(keyword in user_message_lower for keyword in hostel_keywords):
        response = HOSTEL_INFO
    elif any(keyword in user_message_lower for keyword in placements_keywords):
        response = PLACEMENTS_INFO
    else:
        # If it's not a pre-defined question, ask the general AI
        response = ask_general_ai(user_message)

    return jsonify({"response": response})

if __name__ == '__main__':
    app.run(debug=True)
