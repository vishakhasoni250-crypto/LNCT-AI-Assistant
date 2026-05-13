from flask import Flask, render_template, request, jsonify
from openai import OpenAI
import random
import os

app = Flask(__name__)

# ============================================
# 🔑 PUT YOUR OPENAI API KEY HERE
# ============================================

client = OpenAI(
    api_key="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"
)

# ============================================
# LNCT INFORMATION
# ============================================

lnct_info = """

LNCT (Lakshmi Narain College of Technology), Bhopal was established in 1993.

Location:
Kalchuri Nagar, Raisen Road, Bhopal, Madhya Pradesh.

Affiliation:
RGPV University and Barkatullah University.

Courses:
B.Tech, BCA, BBA, MCA, MBA, M.Tech, Pharmacy, AI/ML, CSE, ECE, EX, Mechanical and Civil.

Admissions:
Admissions are based on JEE Main and DTE MP counseling.

Placements:
Top recruiters are TCS, Infosys, Wipro, Capgemini, HCL and Cognizant.

Average Package:
4 LPA to 7 LPA.

Highest Package:
Up to 1.12 crore in some placement records.

Campus:
50-acre WiFi enabled campus with labs, library, hostel, sports and canteen.

Hostel:
Separate hostels for boys and girls available.

Official Website:
https://lnct.ac.in

"""

# ============================================
# RULE BASED RESPONSES
# ============================================

responses = {

    "greetings": [
        "Hello 👋 Welcome to LNCT AI Assistant.",
        "Hi 😊 Ask me anything about LNCT Bhopal.",
        "Hey there! How can I help you regarding LNCT?"
    ],

    "about": [
        "LNCT is one of the top private engineering colleges in Bhopal established in 1993."
    ],

    "courses": [
        "LNCT offers B.Tech, BCA, MCA, MBA, BBA, Pharmacy, M.Tech and AI/ML courses."
    ],

    "bca": [
        "BCA fees in LNCT are approximately ₹60,000 to ₹65,000 per year."
    ],

    "bba": [
        "BBA fees in LNCT are approximately ₹55,000 to ₹75,000 per year."
    ],

    "mca": [
        "MCA fees in LNCT are approximately ₹75,000 per year."
    ],

    "mba": [
        "MBA fees are approximately ₹1.38 lakh total."
    ],

    "pharmacy": [
        "Pharmacy fees are approximately ₹75,000 per year."
    ],

    "btech": [
        "B.Tech fees are approximately ₹5.76 lakh to ₹6.24 lakh total."
    ],

    "fees": [
        "LNCT course fees depend on the branch and course selected."
    ],

    "placement": [
        "LNCT has strong placements with companies like TCS, Infosys, HCL, Capgemini and Wipro."
    ],

    "average package": [
        "Average package in LNCT is around ₹4 LPA to ₹7 LPA."
    ],

    "highest package": [
        "Highest package reported in LNCT is up to ₹1.12 crore in some records."
    ],

    "hostel": [
        "LNCT provides separate hostels for boys and girls with WiFi and mess facilities."
    ],

    "hostel fees": [
        "Hostel fees in LNCT are approximately ₹58,000 to ₹95,000 yearly."
    ],

    "location": [
        "LNCT is located at Kalchuri Nagar, Raisen Road, Bhopal."
    ],

    "admission": [
        "Admissions are mainly based on JEE Main and DTE Madhya Pradesh counseling."
    ],

    "recruiters": [
        "Top recruiters at LNCT include TCS, Infosys, HCL, Capgemini, Wipro and Cognizant."
    ],

    "campus": [
        "LNCT has a 50-acre WiFi-enabled campus with labs, library, sports grounds and smart classrooms."
    ],

    "facilities": [
        "LNCT provides labs, library, canteen, auditorium, sports facilities, WiFi and hostel."
    ],

    "library": [
        "LNCT has a large library with books, journals and digital resources."
    ],

    "labs": [
        "LNCT has advanced labs for Computer Science, Mechanical, Electrical and Civil branches."
    ],

    "contact": [
        "Admission helpline numbers are 9109971001 and 9109971002."
    ],

    "website": [
        "Official website of LNCT is https://lnct.ac.in"
    ]
}

# ============================================
# RULE BASED FUNCTION
# ============================================

def rule_based_response(user_input):

    user_input = user_input.lower()

    if any(word in user_input for word in ["hello", "hi", "hey"]):
        return random.choice(responses["greetings"])

    elif "bca" in user_input:
        return responses["bca"][0]

    elif "bba" in user_input:
        return responses["bba"][0]

    elif "mca" in user_input:
        return responses["mca"][0]

    elif "mba" in user_input:
        return responses["mba"][0]

    elif "pharmacy" in user_input:
        return responses["pharmacy"][0]

    elif "btech" in user_input or "b.tech" in user_input:
        return responses["btech"][0]

    elif "fee" in user_input:
        return responses["fees"][0]

    elif any(word in user_input for word in ["placement", "job"]):
        return responses["placement"][0]

    elif "average package" in user_input:
        return responses["average package"][0]

    elif "highest package" in user_input:
        return responses["highest package"][0]

    elif "hostel fees" in user_input:
        return responses["hostel fees"][0]

    elif "hostel" in user_input:
        return responses["hostel"][0]

    elif "admission" in user_input:
        return responses["admission"][0]

    elif "recruiter" in user_input or "company" in user_input:
        return responses["recruiters"][0]

    elif "campus" in user_input:
        return responses["campus"][0]

    elif "facility" in user_input:
        return responses["facilities"][0]

    elif "library" in user_input:
        return responses["library"][0]

    elif "lab" in user_input:
        return responses["labs"][0]

    elif "contact" in user_input:
        return responses["contact"][0]

    elif "website" in user_input:
        return responses["website"][0]

    elif "location" in user_input or "address" in user_input:
        return responses["location"][0]

    elif "course" in user_input:
        return responses["courses"][0]

    elif "lnct" in user_input or "college" in user_input:
        return responses["about"][0]

    return None


# ============================================
# AI RESPONSE
# ============================================

def ai_response(user_input):

    try:

        completion = client.chat.completions.create(

            model="gpt-4o-mini",

            messages=[

                {
                    "role": "system",
                    "content": f"""

You are LNCT AI Assistant.

Use this LNCT information:

{lnct_info}

Answer politely and clearly.

"""
                },

                {
                    "role": "user",
                    "content": user_input
                }

            ]

        )

        return completion.choices[0].message.content

    except Exception as e:

        print("ERROR:", e)

        return "⚠️ AI is not working right now."


# ============================================
# HOME
# ============================================

@app.route("/")
def home():
    return render_template("index.html")


# ============================================
# CHAT
# ============================================

@app.route("/chat", methods=["POST"])
def chat():

    user_input = request.json["message"]

    response = rule_based_response(user_input)

    if response is None:
        response = ai_response(user_input)

    return jsonify({
        "reply": response
    })


# ============================================
# RUN
# ============================================

if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 5000)),
        debug=True
    )