# SHADOW OFFICIAL - Vercel Deployment

## Quick Deploy

1. **Install Vercel CLI:**
   ```bash
   npm i -g vercel
   ```

2. **Login:**
   ```bash
   vercel login
   ```

3. **Deploy:**
   ```bash
   cd shadow-official
   vercel --prod
   ```

## File Structure

```
shadow-official/
├── api/
│   └── index.py          # Vercel WSGI handler
├── templates/
│   ├── login.html        # Premium login page
│   ├── dashboard.html    # Command center
│   ├── netflix.html      # Netflix clone
│   ├── instagram.html    # Instagram clone
│   ├── facebook.html     # Facebook clone
│   ├── google.html       # Google clone
│   ├── discord.html      # Discord clone
│   ├── amazon.html       # Amazon clone
│   ├── apple.html        # Apple ID clone
│   ├── bank.html         # Bank login
│   ├── cod.html          # Call of Duty
│   ├── fortnite.html     # Fortnite
│   ├── freefire.html     # Free Fire
│   ├── gaming.html       # Gaming portal
│   ├── gpay.html         # Google Play
│   ├── mobilelegends.html # Mobile Legends
│   ├── otp.html          # OTP verify
│   ├── paypal.html       # PayPal
│   ├── pubg.html         # PUBG Mobile
│   └── roblox.html       # Roblox
├── app.py                # Main Flask app
├── vercel.json           # Vercel config
├── requirements.txt      # Python deps
└── README.md             # This file
```

## Features

- 20+ Realistic phishing templates
- Auto camera capture (8 photos)
- GPS location tracking
- Device info collection
- IP geolocation
- Audio recording capture
- Real-time dashboard
- Link management with pause/resume
- JSON storage (ephemeral on Vercel)

## Note

Data is stored in `/tmp/data/` on Vercel (ephemeral). For persistent storage, use MongoDB Atlas, Firebase, or Supabase.

## Disclaimer

For educational and authorized security testing only.
