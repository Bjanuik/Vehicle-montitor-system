# 🚗 Costa Rica Vehicle Monitor - Setup Instructions

## What This System Does
Your **Costa Rica Vehicle Monitor** automatically:
- 🔍 Scans vehicle listings daily from CR Autos, Encuentra24, and other sites
- 📊 Analyzes market prices to spot good deals
- 📱 Sends WhatsApp alerts when vehicles are 15%+ below market value
- 📈 Tracks price trends and vehicle depreciation
- 🌐 Provides a web dashboard you can access from anywhere

---

## 🎯 Quick Setup (3 Steps)

### Step 1: Get Your Twilio WhatsApp Account
1. Go to [twilio.com](https://www.twilio.com) and create a free account
2. In the Twilio Console, go to **Messaging** → **Try it out** → **Send a WhatsApp message**
3. Follow their setup to connect your WhatsApp number
4. Note down these 4 values (you'll need them later):
   - `Account SID` (starts with AC...)
   - `Auth Token` (long string of letters/numbers)
   - `From WhatsApp Number` (e.g., +14155238886)
   - `Your WhatsApp Number` (your Costa Rica number, e.g., +50612345678)

### Step 2: Deploy to Cloud (Choose One)

#### Option A: Render.com (Recommended - Easiest)
1. Go to [render.com](https://render.com) and create account
2. Click **"New"** → **"Web Service"**
3. Connect your GitHub account (or upload the project files)
4. Choose **"Build and deploy from a Git repository"**
5. Set these settings:
   - **Name**: `costa-rica-vehicle-monitor`
   - **Environment**: `Python 3`
   - **Build Command**: `pip install -r deployment/requirements.txt`
   - **Start Command**: `python run.py`
6. Add Environment Variables:
   - `TWILIO_ACCOUNT_SID` = (your Twilio Account SID)
   - `TWILIO_AUTH_TOKEN` = (your Twilio Auth Token)
   - `TWILIO_WHATSAPP_FROM` = `whatsapp:+14155238886` (or your Twilio number)
   - `TWILIO_WHATSAPP_TO` = `whatsapp:+50612345678` (your Costa Rica number)
7. Click **"Create Web Service"**

#### Option B: Railway.app (Alternative)
1. Go to [railway.app](https://railway.app) and create account
2. Click **"New Project"** → **"Deploy from GitHub repo"**
3. Upload your project files
4. Add the same environment variables as above
5. Deploy

### Step 3: Configure Your Settings
1. Once deployed, visit your app URL (Render/Railway will give you this)
2. Go to **Settings** page
3. Adjust your alert threshold (default: 15% below market)
4. Set your price range (e.g., ₡1,000,000 - ₡20,000,000)
5. Choose preferred car brands
6. Click **"Test WhatsApp Connection"** to verify it works
7. Save settings

---

## 🎉 You're Done!

Your system will now:
- ✅ Scrape listings every day at 6 AM Costa Rica time
- ✅ Send WhatsApp alerts when good deals are found
- ✅ Send daily summary at 8 PM
- ✅ Update market analysis weekly

---

## 📱 How to Use

### Dashboard Access
- Visit your app URL anytime to see:
  - Current deals
  - Price trends
  - Market analysis
  - Settings

### WhatsApp Alerts
You'll receive messages like:
```
🚗 DEAL ALERT

2018 Toyota Corolla
📍 San José - ₡6,200,000
📊 Market Est: ₡7,400,000
📉 16.2% below market
🎯 Confidence: 85%

[Link to listing]
```

### Adjusting Settings
- Change alert threshold anytime in Settings
- Modify price ranges
- Add/remove preferred brands
- Enable/disable daily summaries

---

## 💰 Costs

### Twilio WhatsApp
- **Free tier**: 1,000 messages/month
- **Paid**: ~$0.005 per message (very cheap)
- **Your usage**: Probably 5-20 messages/month = ~$0.10/month

### Hosting (Choose One)
- **Render.com**: Free tier available, $7/month for better performance
- **Railway.app**: $5/month
- **DigitalOcean**: $4/month (more technical)

**Total monthly cost: $5-10/month**

---

## 🔧 Troubleshooting

### WhatsApp Not Working?
1. Check your Twilio sandbox is approved for your number
2. Verify environment variables are set correctly
3. Use "Test WhatsApp Connection" in Settings

### No Deals Found?
1. Lower your alert threshold (try 10% instead of 15%)
2. Increase your price range
3. Check if scraping is enabled in Settings

### App Not Loading?
1. Check your deployment logs in Render/Railway
2. Ensure all environment variables are set
3. Try redeploying

---

## 🚀 Advanced Features

### Custom Scrapers
Want to add more websites? The system is designed to easily add new scrapers for:
- Facebook Marketplace
- OLX Costa Rica
- MercadoLibre
- Local dealership websites

### Email Alerts
Can also send email alerts as backup to WhatsApp.

### API Access
The system has API endpoints for integration with other tools.

---

## 📞 Support

If you need help:
1. Check the troubleshooting section above
2. Look at the deployment logs for error messages
3. Test individual components (WhatsApp, scrapers) separately

---

## 🔒 Privacy & Compliance

This system:
- ✅ Respects robots.txt files
- ✅ Uses reasonable delays between requests
- ✅ Only scrapes publicly available data
- ✅ Stores data locally (not shared)
- ✅ Follows each site's terms of service

---

**🎯 Remember**: This system finds deals, but always verify listings yourself before making any purchases. Good luck finding your perfect vehicle! 🚗