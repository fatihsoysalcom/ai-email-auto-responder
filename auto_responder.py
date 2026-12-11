import re

def generate_auto_response(email_subject, email_body):
    """Generates an intelligent auto-response based on email content."""

    # Basic keyword matching for common queries
    if re.search(r'meeting|randevu', email_subject, re.IGNORECASE) or \
       re.search(r'meeting|randevu|schedule', email_body, re.IGNORECASE):
        return "Teşekkürler, toplantı talebinizi aldık. En kısa sürede sizinle iletişime geçeceğiz."

    elif re.search(r'support|destek|help|yardım', email_subject, re.IGNORECASE) or \
         re.search(r'support|destek|help|yardım', email_body, re.IGNORECASE):
        return "Yardım talebiniz için teşekkür ederiz. Destek ekibimiz sorununuzu inceleyecektir."

    elif re.search(r'invoice|fatura|payment|ödeme', email_subject, re.IGNORECASE) or \
         re.search(r'invoice|fatura|payment|ödeme', email_body, re.IGNORECASE):
        return "Fatura veya ödeme bilgileriniz için ilgili departmanımız size yardımcı olacaktır."

    else:
        # Generic response for unclassified emails
        return "Mesajınız için teşekkür ederiz. Talebinizi aldık ve en kısa sürede yanıt vereceğiz."

if __name__ == "__main__":
    # Example 1: Meeting request
    subject1 = "Toplantı Talebi"
    body1 = "Merhaba, önümüzdeki hafta bir toplantı ayarlayabilir miyiz?"
    response1 = generate_auto_response(subject1, body1)
    print(f"Subject: {subject1}\nBody: {body1}\nResponse: {response1}\n\n")

    # Example 2: Support request
    subject2 = "Yardım Lütfen"
    body2 = "Uygulamada bir hata alıyorum, destek gerekiyor."
    response2 = generate_auto_response(subject2, body2)
    print(f"Subject: {subject2}\nBody: {body2}\nResponse: {response2}\n\n")

    # Example 3: Generic email
    subject3 = "Genel Soru"
    body3 = "Ürünleriniz hakkında bilgi almak istiyorum."
    response3 = generate_auto_response(subject3, body3)
    print(f"Subject: {subject3}\nBody: {body3}\nResponse: {response3}\n\n")

    # Example 4: Payment inquiry (Turkish)
    subject4 = "Ödeme Bilgisi"
    body4 = "Son ödememle ilgili bir sorum var."
    response4 = generate_auto_response(subject4, body4)
    print(f"Subject: {subject4}\nBody: {body4}\nResponse: {response4}\n\n")
