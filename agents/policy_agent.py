# agents/policy_agent.py
from rag.retriever import load_retriever

# Load retriever once
retriever = load_retriever()

# Dummy product database for Product Availability
PRODUCTS = {
    "men trouser": True,
    "women dress": True,
    "kids shirt": False,
    "jeans": True,
    "jacket": False
}

# Map keywords → sections
SECTION_MAP = {
    "return": "Return Policy",
    "refund": "Refund Policy",
    "exchange": "Exchange Policy",
    "shipping": "Shipping Policy",
    "cancel": "Cancellation Policy",
    "damaged or defective": "Damaged or Defective Items",
    "support": "Contact Support",
    "order": "Order Tracking",
    "product": "Product Availability",
    "complaint": "Complaint Handling"
}

# ---------------- PRODUCT AVAILABILITY FUNCTION ---------------- #
def check_product_availability(query: str) -> str:
    query = query.lower()
    for product in PRODUCTS:
        if product in query:
            if PRODUCTS[product]:
                return f"✅ **Product Availability**\n\nYes, {product.title()} is available."
            else:
                return f"❌ **Product Availability**\n\nSorry, {product.title()} is currently out of stock."
    return "❌ Product not found. Please check the product name."

# ---------------- MAIN POLICY AGENT ---------------- #
def policy_agent(query: str) -> str:
    query_lower = query.lower()

    # Step 0: Check product availability first
    for product in PRODUCTS:
        if product in query_lower:
            return check_product_availability(query)

    # Step 1: Detect section
    matched_section = None
    for keyword, section in SECTION_MAP.items():
        if keyword in query_lower:
            matched_section = section
            break

    if not matched_section:
        return "🤖 Please ask about Return, Refund, Shipping, Order Tracking, Product Availability, or Complaint."

    # ---------------- HANDLE NON-PDF RESPONSES ---------------- #
    if matched_section == "Order Tracking":
        return "📦 **Order Tracking**\n\nYour order is currently in transit and will be delivered within 3–5 business days."

    if matched_section == "Product Availability":
        return "✅ **Product Availability**\n\nPlease specify the product name to check availability."

    if matched_section == "Complaint Handling":
        return "🚨 **Complaint Handling**\n\nYour complaint has been registered. Our support team will contact you within 24–48 hours."

    if matched_section == "Contact Support":
        return "📞 **Contact Support**\n\nFor any issues, contact our support team at support@clothingstore.com."

    # ---------------- PDF RETRIEVAL FOR POLICIES ---------------- #
    docs = retriever.vectorstore.similarity_search(query, k=3)

    extracted_text = ""
    capture = False

    for doc in docs:
        lines = doc.page_content.split("\n")

        for line in lines:
            line = line.strip()

            # Start capturing when section found
            if matched_section.lower() in line.lower():
                capture = True
                extracted_text += line + "\n"
                continue

            # Stop at next section
            if capture and any(
                sec.lower() in line.lower() for sec in SECTION_MAP.values()
                if sec != matched_section
            ):
                break

            if capture:
                extracted_text += line + "\n"

    if not extracted_text.strip():
        return f"📄 **{matched_section}**\n\nInformation not found in document."

    return f"📄 **{matched_section}**\n\n{extracted_text.strip()}"