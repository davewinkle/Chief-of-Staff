# EmailJS Setup Guide — AI Readiness Survey

Follow these steps once and your survey will automatically email results to every respondent and send you a lead notification. Takes about 20 minutes.

---

## Step 1 — Create a Free EmailJS Account

1. Go to [emailjs.com](https://emailjs.com) and click **Sign Up Free**
2. The free plan allows 200 emails/month — plenty to start
3. Confirm your email and log in

---

## Step 2 — Add Your Gmail as an Email Service

1. In the EmailJS dashboard, click **Email Services** in the left sidebar
2. Click **Add New Service**
3. Choose **Gmail**
4. Click **Connect Account** and authorize with your `dave@precisiongrowthadv.com` Gmail
5. Give it a name like `PGA Gmail`
6. Click **Create Service**
7. **Copy the Service ID** — it looks like `service_xxxxxxx`. You'll need this.

---

## Step 3 — Create the Respondent Results Template

This is the email sent to the person who fills out the survey.

1. Click **Email Templates** in the sidebar
2. Click **Create New Template**
3. Set the template name: `Survey Results`
4. In the **To Email** field, enter: `{{to_email}}`
5. In the **To Name** field, enter: `{{to_name}}`
6. In the **From Name** field, enter: `Dave Winkle — Precision Growth Advisors`
7. In the **Reply To** field, enter: `dave@precisiongrowthadv.com`
8. In the **Subject** field, enter:
   ```
   {{first_name}}, your AI Readiness Score is {{score}}/50 — {{tier_label}}
   ```
9. Click the **HTML Editor** tab (not the visual editor)
10. **Delete all existing content** in the editor
11. Open the file `emailjs_respondent_template.html` from your website folder
12. Copy the entire file contents and paste it into the EmailJS HTML editor
13. Click **Save**
14. **Copy the Template ID** — it looks like `template_xxxxxxx`. You'll need this.

> **Important note on `{{{question_tips_html}}}`:** EmailJS uses triple curly braces `{{{ }}}` for unescaped HTML. When you paste the template, make sure that variable stays as triple braces — the editor may auto-escape it to double braces. Check and fix if needed.

---

## Step 4 — Create the Admin Lead Notification Template

This is the email sent to you whenever someone completes the survey.

1. Click **Create New Template** again
2. Set the template name: `Survey Lead Notification`
3. In the **To Email** field, enter: `{{to_email}}`  *(the template sends to dave@precisiongrowthadv.com — set in the code)*
4. In the **From Name** field, enter: `PGA Survey Bot`
5. In the **Subject** field, enter:
   ```
   🎯 New Survey Lead: {{lead_name}} at {{lead_company}} — {{tier_label}} ({{score}}/50)
   ```
6. Click the **HTML Editor** tab
7. Delete all existing content
8. Open `emailjs_admin_template.html` from your website folder
9. Copy and paste the entire contents into the EmailJS HTML editor
10. Click **Save**
11. **Copy this Template ID** too — it's different from the first one

---

## Step 5 — Get Your Public Key

1. In the EmailJS dashboard, click your **account name** (top right) → **Account**
2. Under **API Keys**, you'll see your **Public Key**
3. Copy it — it looks like a random string

---

## Step 6 — Wire the Keys into survey.html

Open `survey.html` and find this block near the top of the `<script>` section:

```javascript
const EMAILJS_PUBLIC_KEY        = 'YOUR_PUBLIC_KEY';
const EMAILJS_SERVICE_ID        = 'YOUR_SERVICE_ID';
const EMAILJS_TEMPLATE_ID       = 'YOUR_TEMPLATE_ID';       // Respondent results email
const EMAILJS_ADMIN_TEMPLATE_ID = 'YOUR_ADMIN_TEMPLATE_ID'; // Lead notification → Dave
```

Replace the four placeholder strings with your actual values:

```javascript
const EMAILJS_PUBLIC_KEY        = 'abc123...';      // from Step 5
const EMAILJS_SERVICE_ID        = 'service_abc...'; // from Step 2
const EMAILJS_TEMPLATE_ID       = 'template_abc...'; // from Step 3
const EMAILJS_ADMIN_TEMPLATE_ID = 'template_xyz...'; // from Step 4
```

Save the file and publish your website.

---

## Step 7 — Test It

1. Go to your live survey at `precisiongrowthadv.com/survey`
2. Complete all 10 questions
3. Enter your own email address in the contact form and submit
4. You should receive two emails within a few seconds:
   - The results email at the address you entered (with score, tips, and Calendly CTA)
   - A lead notification at `dave@precisiongrowthadv.com`
5. If emails don't arrive, check the EmailJS dashboard under **Email Logs** to see what happened

---

## Troubleshooting

**Emails not sending at all:** Check the browser console (F12 → Console tab) for EmailJS error messages. Most common issue is a wrong Service ID or Template ID.

**`question_tips_html` shows up as raw text instead of formatted HTML:** In your EmailJS template, make sure the variable is `{{{question_tips_html}}}` (triple braces), not `{{question_tips_html}}` (double braces). Double braces escape the HTML; triple braces render it.

**Free plan limit:** EmailJS free allows 200 emails/month. Each survey completion sends 2 emails (one to respondent, one to you). So 200 emails = 100 survey completions per month before you'd need to upgrade to their $15/month plan.

---

## Files Reference

| File | Purpose |
|------|---------|
| `survey.html` | Main survey — the 4 API keys go in the `<script>` section |
| `emailjs_respondent_template.html` | HTML to paste into EmailJS Template 1 (results to respondent) |
| `emailjs_admin_template.html` | HTML to paste into EmailJS Template 2 (lead notification to Dave) |
| `emailjs_setup_guide.md` | This guide |
