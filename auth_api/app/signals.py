from django.db.models.signals import post_save
from django.dispatch.dispatcher import receiver
from django.contrib.auth.models import User
from django.core.mail import send_mail
@receiver(post_save,sender=User)


def send_notification(sender,instance,created,**kwargs):
    if created:

        send_mail(subject="user register confirmation",
                  message="thankyou for creating user account",
                  from_email='jithu7203@gmail.com',
                  recipient_list=[instance.email],
                  fail_silently=True)


        import os
        from twilio.rest import Client

        from dotenv import load_dotenv
        load_dotenv()
        import os
        account_sid=os.getenv('account_sid')
        auth_token=os.getenv('auth_token')

        client = Client(account_sid, auth_token)

        message = client.messages.create(
            to="+917736135173",
            from_="+17372508034",
            body="sms_appointment_reminders",
        )

        print(message.sid)