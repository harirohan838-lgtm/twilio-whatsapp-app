#!/usr/bin/env python
# coding: utf-8

# In[2]:


'pip install twilio'


# In[3]:


from twilio.rest import Client
print("Twilio import successful ✅")


# In[6]:


from twilio.rest import Client

account_sid = "AC2b8592bc926e849e27905d673e7f493a"
auth_token = "38b85f4464f87e2664dcf7b7094dc73d"

client = Client(account_sid, auth_token)

message = client.messages.create(
    from_='whatsapp:+14155238886',
    body='Hi Rohan, WhatsApp automation successful ✅,
    to='whatsapp:+919791073075'
)

print(message.sid)


# In[5]:


msg_status = client.messages(message.sid).fetch()
print(msg_status.status)


# In[ ]:




