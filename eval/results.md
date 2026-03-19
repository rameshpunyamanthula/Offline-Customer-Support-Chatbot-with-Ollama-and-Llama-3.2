# Scoring Rubric

- **Relevance (1–5)**: How well does the response address the customer's query?  
  - 1 = Irrelevant  
  - 3 = Partially addresses the question  
  - 5 = Perfectly relevant and on-topic  

- **Coherence (1–5)**: Is the response grammatically correct and easy to understand?  
  - 1 = Incoherent / confusing  
  - 3 = Understandable but with minor issues  
  - 5 = Flawless and very clear  

- **Helpfulness (1–5)**: Does the response provide a useful, actionable answer?  
  - 1 = Not helpful  
  - 3 = Somewhat helpful but incomplete  
  - 5 = Very helpful, with clear next steps for the customer  


# Evaluation Results

| Query # | Customer Query | Prompting Method | Response | Relevance (1-5) | Coherence (1-5) | Helpfulness (1-5) |
|--------:|---------------|------------------|----------|-----------------|----------------|-------------------|
| 1 | My discount code is not working at checkout. | Zero-Shot | Asking for details and error message | 5 | 5 | 4 |
| 1 | My discount code is not working at checkout. | One-Shot | Asking for code and issue clarification | 5 | 5 | 4 |
| 2 | How do I track the shipping status of my recent order? | Zero-Shot | Gives steps + link + support option | 5 | 5 | 5 |
| 2 | How do I track the shipping status of my recent order? | One-Shot | Gives steps + mentions email tracking | 5 | 5 | 5 |
| 3 | I was charged twice for the same order. What should I do? | Zero-Shot | Asks for order/payment details | 5 | 5 | 5 |
| 3 | I was charged twice for the same order. What should I do? | One-Shot | Asks details + status clarification | 5 | 5 | 4 |
| 4 | The payment keeps failing even though my card works on other sites. | Zero-Shot | Asks for error + troubleshooting | 5 | 5 | 4 |
| 4 | The payment keeps failing even though my card works on other sites. | One-Shot | Gives troubleshooting steps + alternatives | 5 | 5 | 5 |
| 5 | How can I change the delivery address after placing an order? | Zero-Shot | Explains limitation + suggests contacting support | 5 | 5 | 5 |
| 5 | How can I change the delivery address after placing an order? | One-Shot | Says not allowed + suggests contacting support | 5 | 5 | 4 |
| 6 | My order shows as delivered, but I never received the package. | Zero-Shot | Asks for details + offers help | 5 | 5 | 5 |
| 6 | My order shows as delivered, but I never received the package. | One-Shot | Similar response, slightly less detailed | 5 | 5 | 4 |
| 7 | How do I cancel an order that I just placed by mistake? | Zero-Shot | Gives clear next steps + alternatives | 5 | 5 | 5 |
| 7 | How do I cancel an order that I just placed by mistake? | One-Shot | Less helpful, more restrictive response | 4 | 5 | 3 |
| 8 | What is your return policy for sale or clearance items? | Zero-Shot | Provides standard policy (possibly incorrect assumption) | 3 | 5 | 3 |
| 8 | What is your return policy for sale or clearance items? | One-Shot | Clear final-sale policy explanation | 5 | 5 | 5 |
| 9 | How long does it take to receive a refund after I return a product? | One-Shot | Gives a typical time frame and mentions processing steps | 5 | 5 | 4 |
| 10 | Can I exchange an item for a different size instead of returning it? | Zero-Shot | Asks for order/item details and explains exchange vs return | 5 | 5 | 4 |
| 10 | Can I exchange an item for a different size instead of returning it? | One-Shot | Clearly explains exchange process and conditions | 5 | 5 | 5 |
| 11 | The item I received is damaged. How do I request a replacement? | Zero-Shot | Asks for photos and order details, explains replacement flow | 5 | 5 | 5 |
| 11 | The item I received is damaged. How do I request a replacement? | One-Shot | Provides direct steps to open a replacement request | 5 | 5 | 5 |
| 12 | I did not receive the confirmation email for my order. | Zero-Shot | Suggests checking spam and verifying email, offers resend | 5 | 5 | 5 |
| 12 | I did not receive the confirmation email for my order. | One-Shot | Similar steps with slightly clearer explanation | 5 | 5 | 5 |
| 13 | How can I update my saved payment method on my account? | Zero-Shot | Explains navigating to account settings and updating payment | 5 | 5 | 5 |
| 13 | How can I update my saved payment method on my account? | One-Shot | Same steps, a bit more concise and user-friendly | 5 | 5 | 5 |
| 14 | Why is my account locked, and how can I unlock it? | Zero-Shot | Explains possible reasons and suggests contacting support | 5 | 5 | 4 |
| 14 | Why is my account locked, and how can I unlock it? | One-Shot | Gives clear unlock steps plus security advice | 5 | 5 | 5 |
| 15 | Do you ship internationally, and what are the shipping charges? | Zero-Shot | Mentions that shipping depends on location, suggests checking shipping page | 4 | 5 | 3 |
| 15 | Do you ship internationally, and what are the shipping charges? | One-Shot | More structured explanation, mentions duties/taxes | 5 | 5 | 5 |
| 16 | Can I combine multiple discount codes on a single order? | Zero-Shot | Gives generic answer, might not clearly state policy | 4 | 5 | 3 |
| 16 | Can I combine multiple discount codes on a single order? | One-Shot | States single-code policy clearly and suggests best option | 5 | 5 | 5 |
| 17 | How do I apply a gift card or store credit to my purchase? | Zero-Shot | Explains where to enter code at checkout | 5 | 5 | 5 |
| 17 | How do I apply a gift card or store credit to my purchase? | One-Shot | Same steps, with clearer step-by-step formatting | 5 | 5 | 5 |
| 18 | The product in the picture looks different from what I received. | Zero-Shot | Asks for photos and order details, mentions return/exchange | 5 | 5 | 5 |
| 18 | The product in the picture looks different from what I received. | One-Shot | Provides more empathetic tone and clearer options | 5 | 5 | 5 |
| 19 | How can I change the email address associated with my account? | Zero-Shot | Explains updating email in profile/settings | 5 | 5 | 5 |
| 19 | How can I change the email address associated with my account? | One-Shot | Same answer with a clearer step sequence | 5 | 5 | 5 |
| 20 | I accidentally subscribed to your newsletter. How do I unsubscribe? | Zero-Shot | Mentions unsubscribe link and account preferences | 5 | 5 | 5 |
| 20 | I accidentally subscribed to your newsletter. How do I unsubscribe? | One-Shot | Also explains email footer link and time for changes to apply | 5 | 5 | 5 |