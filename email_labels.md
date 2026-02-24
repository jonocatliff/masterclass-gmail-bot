# Gmail Labels & Classification Logic

This file defines the taxonomy for the AI Gmail Processing Bot based on your actual Gmail labels. Each label includes its Gmail Label ID, a description of its purpose, and 10 example subject lines to guide the LLM's classification.

## Default Categories (System Labels)

### Primary
- **Label ID**: `CATEGORY_PERSONAL`
- **Description**: Direct, person-to-person communications that are important but don't fall into custom user labels.
- **Example Subject Lines**:
  1. "Are we still on for lunch tomorrow?"
  2. "Check out these photos from the wedding!"
  3. "Quick question about the weekend plans"
  4. "Happy Birthday! Hope you have a great day"
  5. "I'm running 5 minutes late to our catch-up"
  6. "Dinner at our place on Friday night?"
  7. "Thoughts on the movie we saw last night?"
  8. "Just checking in - how's the new job going?"
  9. "Did you leave your jacket at my house?"
  10. "Let's catch up soon, it's been a while"

### Promotions
- **Label ID**: `CATEGORY_PROMOTIONS`
- **Description**: Marketing emails, newsletters, sales announcements, and promotional offers.
- **Example Subject Lines**:
  1. "Flash Sale: 50% Off Everything Today Only!"
  2. "Your weekly digest of top stories and trends"
  3. "Don't miss out - exclusive member discount inside"
  4. "Introducing our new summer collection"
  5. "Get a free gift with your next purchase"
  6. "Your 20% off coupon code is about to expire"
  7. "Upgrade now and get 3 months of premium free"
  8. "Limited Time: Save big on your next flight"
  9. "Discover the best deals for your home office"
  10. "A special gift just for you, [Name]"

### Social
- **Label ID**: `CATEGORY_SOCIAL`
- **Description**: Notifications from social networks, media-sharing sites, and community platforms.
- **Example Subject Lines**:
  1. "John Doe started following you on Twitter"
  2. "You have a new friend request on Facebook"
  3. "Someone commented on your latest post"
  4. "New message from a group you follow"
  5. "Your LinkedIn profile was viewed 10 times today"
  6. "Reminder: You have 3 unread notifications"
  7. "Check out what your friends are pinning"
  8. "Find out who's birthday it is today on Snapchat"
  9. "Someone tagged you in a photo"
  10. "New reply to your comment on Reddit"

### Updates
- **Label ID**: `CATEGORY_UPDATES`
- **Description**: Automated notifications, receipts, billing statements, and transactional confirmations.
- **Example Subject Lines**:
  1. "Your order #12345 has been shipped"
  2. "Payment confirmation for your monthly subscription"
  3. "Your flight to San Francisco is confirmed"
  4. "Your utility bill is now available for review"
  5. "Security alert: New login from an unknown device"
  6. "Your password has been successfully updated"
  7. "Shipping update: Your package is out for delivery"
  8. "Important: Your account statement is ready"
  9. "Appointment reminder: Tuesday at 10:00 AM"
  10. "Your reservation at The Bistro is confirmed"

### Forums
- **Label ID**: `CATEGORY_FORUMS`
- **Description**: Emails from online discussion groups, mailing lists, and forums.
- **Example Subject Lines**:
  1. "New reply to your thread in Python Devs"
  2. "Weekly digest from the Home Gardening community"
  3. "Join the discussion on the latest tech trends"
  4. "Your post has been upvoted in the Photography forum"
  5. "Trending topics in the Startup Founders group"
  6. "A member sent you a message in Gamer Haven"
  7. "Latest announcement from your local HOA"
  8. "Follow-up: Someone answered your question on Stack"
  9. "Summary of today's discussions in Book Club"
  10. "New activity in the DIY Woodworking group"

## User Created Labels

### Personal
- **Label ID**: `Label_4989457191661907573`
- **Description**: Personal emails that have been explicitly categorized into the "Personal" label.
- **Example Subject Lines**:
  1. "Family reunion details for next month"
  2. "Can you believe what happened today?"
  3. "Hey! Just wanted to say hi"
  4. "Invitation to our housewarming party"
  5. "New photos of the baby!"
  6. "Planning the trip - what do you think?"
  7. "Checking in on how you are feeling"
  8. "That restaurant we talked about"
  9. "Forwarding a funny video I found"
  10. "See you at the airport!"

### Recruitment
- **Label ID**: `Label_6028289483376890344`
- **Description**: Emails related to hiring, job applications, interviews, and talent acquisition.
- **Example Subject Lines**:
  1. "Interview Request: Senior Software Engineer"
  2. "Application received for [Job Title]"
  3. "Follow-up on your interview with Google"
  4. "New candidate for the Designer role"
  5. "Schedule a screening call"
  6. "Job Offer: Marketing Manager position"
  7. "We've reviewed your resume"
  8. "Introduction from our recruiting team"
  9. "Feedback on your technical assessment"
  10. "Onboarding details for your first day"

### Accounting
- **Label ID**: `Label_6104253795569672932`
- **Description**: Invoices, tax documents, bank alerts, and financial reports.
- **Example Subject Lines**:
  1. "Invoice #2024-001 for July Services"
  2. "Receipt for your recent purchase at Apple"
  3. "Low balance alert for your checking account"
  4. "Important tax information: 1099 form available"
  5. "Credit card statement for period ending May 30"
  6. "Dividend payment notification for [Ticker]"
  7. "Transfer of $1,000 to your savings account"
  8. "Your loan application has been received"
  9. "Monthly expense summary for the department"
  10. "Suspicious activity alert: Please verify transaction"

### Sales
- **Label ID**: `Label_5547286397672346922`
- **Description**: Sales inquiries, lead generation, and business development outreach.
- **Example Subject Lines**:
  1. "Interested in your consulting services"
  2. "Request for proposal (RFP) - Q4 Marketing"
  3. "New inbound lead from your website"
  4. "Follow-up on our meeting at the conference"
  5. "Can we discuss a potential partnership?"
  6. "Demo request for your AI product"
  7. "Question about your pricing plans"
  8. "Referral from a mutual contact"
  9. "Introduction: Solutions for your business"
  10. "Checking if you have budget for [Service]"

### Misc
- **Label ID**: `Label_4704675443450905433`
- **Description**: Catch-all for emails that don't fit into any specific category above.
- **Example Subject Lines**:
  1. "Miscellaneous info for your records"
  2. "Thought you might find this interesting"
  3. "General inquiry from the contact form"
  4. "Newsletter update (non-promotional)"
  5. "Random question about your blog post"
  6. "Invitation to a local community event"
  7. "FYI: Changes to store hours nearby"
  8. "Sharing a resource I found today"
  9. "Quick heads up on the neighborhood watch"
  10. "Note from the library"

### AI Processed (Internal)
- **Label ID**: `Label_7`
- **Description**: System label used to mark emails that have already been handled by this bot.
- **Example Subject Lines**: N/A (Internal system use)
