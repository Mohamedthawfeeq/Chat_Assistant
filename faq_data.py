"""
Predefined FAQ database for multiple industries.
Each FAQ entry has keywords for matching, an answer, and optional suggestions.
"""

FAQ_DATABASE = {
    "ecommerce": [
        {
            "keywords": ["track", "tracking", "where is my order", "order status"],
            "answer": "📦 **Order Tracking**\n\nTo track your order:\n1. Go to **My Orders** in your account\n2. Click on the order you want to track\n3. Select **Track Package**\n\nAlternatively, check your email for a tracking link sent at shipment.\n\n> Standard delivery: 3-5 business days\n> Express delivery: 1-2 business days",
            "suggestions": ["View my orders", "Contact shipping carrier", "Report missing package"]
        },
        {
            "keywords": ["return", "refund", "money back", "send back"],
            "answer": "↩️ **Returns & Refunds**\n\nOur return policy:\n- **30-day** return window from delivery date\n- Items must be in original condition\n- Refunds processed in **5-7 business days**\n\nTo start a return:\n1. Go to **My Orders**\n2. Select the item → **Return Item**\n3. Choose your reason and preferred refund method",
            "suggestions": ["Start a return", "Check refund status", "Return policy details"]
        },
        {
            "keywords": ["cancel", "cancellation", "cancel order"],
            "answer": "❌ **Order Cancellation**\n\nYou can cancel an order within **1 hour** of placing it:\n1. Go to **My Orders**\n2. Find your order → Click **Cancel**\n\n⚠️ If the order has already shipped, you'll need to initiate a **return** instead.",
            "suggestions": ["Cancel my order", "Modify my order", "Contact support"]
        },
        {
            "keywords": ["payment", "charged", "billing", "invoice"],
            "answer": "💳 **Payment & Billing**\n\nWe accept: Visa, Mastercard, Amex, PayPal, and UPI.\n\nIf you were charged incorrectly:\n1. Check your order confirmation email\n2. Compare with your bank statement\n3. If discrepancy found, contact us with your order number\n\nRefunds for payment errors are processed within **2-3 business days**.",
            "suggestions": ["View my invoices", "Report billing issue", "Change payment method"]
        },
        {
            "keywords": ["shipping", "delivery time", "how long", "estimated"],
            "answer": "🚚 **Shipping Information**\n\n| Method | Time | Cost |\n|--------|------|------|\n| Standard | 3-5 days | ₹49 |\n| Express | 1-2 days | ₹149 |\n| Same Day | Today | ₹299 |\n| Free | 5-7 days | Free (orders over ₹499) |",
            "suggestions": ["Track my order", "Change delivery address", "Upgrade shipping"]
        }
    ],

    "banking": [
        {
            "keywords": ["balance", "account balance", "check balance", "how much"],
            "answer": "💰 **Account Balance**\n\nYou can check your balance through:\n- 📱 **Mobile App**: Home screen shows live balance\n- 🌐 **Net Banking**: Login → Dashboard\n- 📞 **Phone Banking**: Call 1800-XXX-XXXX\n- 🏧 **ATM**: Any of our 15,000+ ATMs\n\n⚠️ For security, never share your balance over chat. Please verify through official channels.",
            "suggestions": ["Open mobile app", "Find nearest ATM", "View transactions"]
        },
        {
            "keywords": ["fraud", "unauthorized", "stolen", "suspicious", "transaction"],
            "answer": "🚨 **Report Fraud — URGENT**\n\n**Act immediately:**\n1. **Block your card** via app or call 1800-XXX-XXXX\n2. Change your **net banking password**\n3. File a complaint within the app under Security → Report Fraud\n\n📋 Keep note of:\n- Unauthorized transaction date & amount\n- Merchant name (if shown)\n\nYour liability is **zero** for reported unauthorized transactions.",
            "suggestions": ["Block my card now", "File fraud complaint", "Talk to security team"]
        },
        {
            "keywords": ["card", "debit card", "credit card", "block card"],
            "answer": "💳 **Card Services**\n\n**Block/Unblock Card:**\nApp → Cards → Select Card → Block/Unblock\n\n**Request New Card:**\nApp → Cards → Request Replacement\n(Delivered in 5-7 business days)\n\n**Card Limits:**\nApp → Cards → Manage Limits\n\n**International Usage:**\nApp → Cards → Enable International Transactions",
            "suggestions": ["Block my card", "Request new card", "Set card limits"]
        },
        {
            "keywords": ["loan", "emi", "personal loan", "home loan", "interest rate"],
            "answer": "🏦 **Loan Information**\n\n| Loan Type | Rate | Tenure |\n|-----------|------|--------|\n| Personal | 10.5% p.a. | Up to 5 years |\n| Home | 8.5% p.a. | Up to 30 years |\n| Auto | 9.5% p.a. | Up to 7 years |\n| Education | 9.0% p.a. | Up to 15 years |\n\nCheck your **pre-approved loan offers** in the app under Loans → My Offers.",
            "suggestions": ["Check my eligibility", "Calculate EMI", "Apply for loan"]
        },
        {
            "keywords": ["atm", "nearest atm", "find atm", "cash"],
            "answer": "🏧 **Find Nearest ATM/Branch**\n\n- 📱 **App**: Home → Locate ATM/Branch\n- 🌐 **Website**: Visit our branch locator\n- 📞 **Call**: 1800-XXX-XXXX for directions\n\nWe have **15,000+ ATMs** across India. Free unlimited withdrawals at our ATMs.",
            "suggestions": ["Open ATM locator", "Branch timings", "ATM cash availability"]
        }
    ],

    "healthcare": [
        {
            "keywords": ["appointment", "book", "schedule", "doctor visit"],
            "answer": "📅 **Book an Appointment**\n\n**Online Booking (Fastest):**\n1. Go to Patient Portal → Appointments\n2. Select Specialty → Choose Doctor\n3. Pick date & time slot\n4. Confirm booking\n\n**By Phone:** Call 1800-HEALTH (1800-432584)\n**Walk-in:** Available Monday-Saturday, 8 AM - 6 PM\n\n⏰ Appointment reminders sent 24 hours before.",
            "suggestions": ["Book appointment now", "Cancel appointment", "Find a specialist"]
        },
        {
            "keywords": ["billing", "bill", "insurance", "payment", "claim"],
            "answer": "💊 **Billing & Insurance**\n\nWe accept all major insurance providers including:\nStar Health, HDFC Ergo, Bajaj Allianz, New India Assurance\n\n**For billing queries:**\n- Patient Portal → Billing → View Bills\n- Download itemized bill for insurance claims\n- Apply for payment plans if needed\n\n📞 Billing helpline: 1800-XXX-XXXX (Mon-Sat, 9 AM - 5 PM)",
            "suggestions": ["View my bill", "Check insurance coverage", "Set up payment plan"]
        },
        {
            "keywords": ["prescription", "medicine", "refill", "medication"],
            "answer": "💊 **Prescription Refills**\n\nTo request a refill:\n1. Patient Portal → Prescriptions → Request Refill\n2. Select medication → Submit\n3. Prescription ready in **1-2 business days**\n\n**Home Delivery:** Available for regular medications (3-5 days)\n\n⚠️ Controlled substances require in-person doctor approval.",
            "suggestions": ["Request refill", "Check prescription status", "Talk to pharmacist"]
        },
        {
            "keywords": ["emergency", "urgent care", "911", "help now"],
            "answer": "🚨 **EMERGENCY — CALL 911 IMMEDIATELY**\n\nIf this is a life-threatening emergency:\n📞 **Call 911** or go to the nearest Emergency Room\n\n**Our 24/7 Urgent Care:**\n📍 123 Health Street (Open 24 hours)\n📞 1800-URGENT\n\n**Nurse Hotline (24/7):** 1800-XXX-XXXX\nFor non-emergency medical questions",
            "suggestions": ["Urgent care locations", "Nurse hotline", "Poison control"]
        },
        {
            "keywords": ["test", "lab", "blood test", "results", "report"],
            "answer": "🔬 **Lab Tests & Results**\n\n**View Results:**\nPatient Portal → Test Results → Select Test\n\nResults available within:\n- Routine blood work: **24-48 hours**\n- Imaging (X-ray/MRI): **24-72 hours**\n- Specialized tests: **3-7 days**\n\n📧 Email notification sent when results are ready.\n\n⚠️ Always discuss results with your doctor for proper interpretation.",
            "suggestions": ["View my results", "Book follow-up", "Ask a doctor"]
        }
    ],

    "general": [
        {
            "keywords": ["hello", "hi", "hey", "good morning", "good afternoon"],
            "answer": "👋 **Hello! Welcome to Customer Support**\n\nI'm your AI assistant, ready to help you with:\n- 🔍 Product/Service information\n- 🛠️ Technical troubleshooting\n- 📋 Account management\n- 📦 Order & billing queries\n- 🤝 Escalation to human agents\n\nHow can I assist you today?",
            "suggestions": ["Account help", "Technical support", "Billing inquiry", "Talk to an agent"]
        },
        {
            "keywords": ["hours", "working hours", "open", "timing", "available"],
            "answer": "🕐 **Support Hours**\n\n| Channel | Hours |\n|---------|-------|\n| AI Chat | 24/7 |\n| Email | 24/7 (reply in 4 hrs) |\n| Phone | Mon-Sat, 9 AM - 8 PM |\n| Live Chat | Mon-Fri, 9 AM - 6 PM |\n\nFor urgent issues outside business hours, our AI is always available!",
            "suggestions": ["Chat now", "Send email", "Call us"]
        },
        {
            "keywords": ["password", "forgot password", "reset password", "login"],
            "answer": "🔐 **Password Reset**\n\n1. Click **'Forgot Password'** on the login page\n2. Enter your registered email address\n3. Check your inbox for reset link *(valid for 30 minutes)*\n4. Create a new strong password\n\n**Tips for a strong password:**\n- Minimum 8 characters\n- Mix of letters, numbers & symbols\n- Don't reuse old passwords",
            "suggestions": ["Reset my password", "Account locked?", "2FA setup"]
        },
        {
            "keywords": ["complaint", "feedback", "not happy", "problem", "issue"],
            "answer": "📝 **Submit a Complaint / Feedback**\n\nWe're sorry to hear you're having an issue. We take all feedback seriously.\n\n**Ways to submit:**\n1. **This chat** — describe your issue and I'll log it\n2. **Email:** support@company.com\n3. **Phone:** 1800-XXX-XXXX\n4. **Online form:** company.com/feedback\n\n📋 All complaints are reviewed within **24 hours** with a formal response in **48-72 hours**.",
            "suggestions": ["Describe my issue", "Escalate to manager", "Track complaint status"]
        }
    ]
}
