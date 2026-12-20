import os


def company_settings(request):
    """Informations de l'entreprise disponibles dans tous les templates.

    Chaque valeur peut être surchargée par une variable d'environnement.
    """
    phone = os.getenv("COMPANY_PHONE", "0663185351")
    digits = "".join(c for c in phone if c.isdigit())
    phone_display = " ".join(digits[i:i + 2] for i in range(0, len(digits), 2)) if len(digits) == 10 else phone
    phone_intl = "+33" + digits[1:] if len(digits) == 10 and digits.startswith("0") else digits
    digits_siren = "".join(c for c in os.getenv("COMPANY_SIREN", "107596413") if c.isdigit())
    siren_fmt = " ".join(digits_siren[i:i + 3] for i in range(0, len(digits_siren), 3))
    rcs = os.getenv("COMPANY_RCS", "Grasse")
    return {
        "company_name": os.getenv("COMPANY_NAME", "RivTrans express"),
        "company_email": os.getenv("COMPANY_EMAIL", "Rivtransexpress06@gmail.com"),
        "company_phone": phone_display,
        "company_phone_link": phone_intl,
        "company_legal_form": os.getenv("COMPANY_LEGAL_FORM", "SARL"),
        "company_legal_form_long": os.getenv("COMPANY_LEGAL_FORM_LONG", "Société à responsabilité limitée"),
        "vehicle_capacity": os.getenv("VEHICLE_CAPACITY", "4 m³"),
        "vehicle_payload": os.getenv("VEHICLE_PAYLOAD", "650 kg"),
        "company_siren": f"{siren_fmt} RCS {rcs}",
        "company_vat": os.getenv("COMPANY_VAT", "FR23 107596413"),
        "company_address": os.getenv("COMPANY_ADDRESS", "28 Avenue Charles Frédéric Gerhardt, 06530 Peymeinade"),
        "company_activities": [
            "Transport routier de marchandises pour compte d'autrui",
            "Activités de déménagement",
            "Livraison, acheminement, distribution et messagerie de colis et marchandises",
            "Location de véhicules utilitaires avec ou sans chauffeur",
        ],
    }
