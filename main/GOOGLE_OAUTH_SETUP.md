# Google OAuth Setup Guide for Bridge Academy

## Overview

This guide explains how to set up Google OAuth authentication for your Bridge Academy Django project. Users will be able to sign up and log in using their Google accounts.

## 🚀 **What's Already Implemented**

✅ **Django Allauth**: Already installed and configured  
✅ **Social Account URLs**: Added to main URL configuration  
✅ **Login/Signup Templates**: Updated with Google OAuth buttons  
✅ **Settings Configuration**: OAuth settings already configured  
✅ **Email Issues Fixed**: Development email backend configured  

## 🔧 **Step 1: Create Google OAuth Credentials**

### 1.1 Go to Google Cloud Console
- Visit: [https://console.cloud.google.com/](https://console.cloud.google.com/)
- Sign in with your Google account

### 1.2 Create a New Project (or select existing)
- Click on the project dropdown at the top
- Click "New Project" or select an existing one
- Give it a name like "Bridge Academy OAuth"

### 1.3 Enable Google+ API
- Go to "APIs & Services" → "Library"
- Search for "Google+ API" or "Google Identity"
- Click on it and click "Enable"

### 1.4 Create OAuth 2.0 Credentials
- Go to "APIs & Services" → "Credentials"
- Click "Create Credentials" → "OAuth 2.0 Client IDs"
- Choose "Web application"

### 1.5 Configure OAuth Consent Screen
- **App name**: Bridge Academy
- **User support email**: Your email
- **Developer contact information**: Your email
- **Authorized domains**: Add your domain (for production)

### 1.6 Configure OAuth Client
- **Name**: Bridge Academy Web Client
- **Authorized JavaScript origins**:
  - `http://localhost:8000` (development)
  - `http://127.0.0.1:8000` (development)
  - `https://yourdomain.com` (production)
- **Authorized redirect URIs**:
  - `http://localhost:8000/accounts/google/login/callback/` (development)
  - `http://127.0.0.1:8000/accounts/google/login/callback/` (development)
  - `https://yourdomain.com/accounts/google/login/callback/` (production)

### 1.7 Save Your Credentials
- Copy the **Client ID** and **Client Secret**
- Keep these secure - you'll need them for the next step

## 🔑 **Step 2: Configure Django Settings**

### 2.1 Update Environment Variables
Add these to your `.env` file:

```bash
# Google OAuth Configuration
GOOGLE_CLIENT_ID=your_google_client_id_here
GOOGLE_CLIENT_SECRET=your_google_client_secret_here
```

### 2.2 Update Django Settings
Add this to your `config/settings.py`:

```python
# Google OAuth Configuration
SOCIALACCOUNT_PROVIDERS = {
    'google': {
        'SCOPE': [
            'profile',
            'email',
        ],
        'AUTH_PARAMS': {
            'access_type': 'online',
        },
        'OAUTH_PKCE_ENABLED': True,
    }
}

# Social Account Settings
SOCIALACCOUNT_AUTO_SIGNUP = True
SOCIALACCOUNT_EMAIL_REQUIRED = True
SOCIALACCOUNT_EMAIL_VERIFICATION = 'none'
```

## 🗄️ **Step 3: Configure Django Admin**

### 3.1 Access Django Admin
- Go to `http://localhost:8000/admin/`
- Login with your admin credentials

### 3.2 Add Google Provider
- Go to **Sites** → **Sites**
- Make sure you have a site with domain `localhost:8000` (development)
- Go to **Social Applications** → **Social applications**
- Click **Add social application**
- Fill in:
  - **Provider**: Google
  - **Name**: Google OAuth
  - **Client ID**: Your Google Client ID
  - **Secret key**: Your Google Client Secret
  - **Sites**: Move your site to "Chosen sites"

## 🧪 **Step 4: Test the Setup**

### 4.1 Test Google OAuth
1. Go to `http://localhost:8000/accounts/signup/`
2. Click "Sign up with Google"
3. You should be redirected to Google's OAuth consent screen
4. After authorization, you should be redirected back and logged in

### 4.2 Verify User Creation
1. Check Django admin → **Users**
2. You should see the new user created from Google
3. Check **User profiles** - a profile should be automatically created

## 🔒 **Step 5: Production Configuration**

### 5.1 Update OAuth Credentials
- Go back to Google Cloud Console
- Update **Authorized JavaScript origins** with your production domain
- Update **Authorized redirect URIs** with your production domain

### 5.2 Update Django Settings
```python
# Production settings
if not DEBUG:
    SOCIALACCOUNT_PROVIDERS = {
        'google': {
            'SCOPE': [
                'profile',
                'email',
            ],
            'AUTH_PARAMS': {
                'access_type': 'online',
            },
            'OAUTH_PKCE_ENABLED': True,
        }
    }
```

### 5.3 Update Site Domain
- In Django admin → **Sites**
- Change the domain from `localhost:8000` to your production domain

## 🐛 **Troubleshooting**

### Common Issues

#### Issue 1: "Invalid redirect URI"
- **Solution**: Check that your redirect URI in Google Console matches exactly
- **Format**: `http://localhost:8000/accounts/google/login/callback/`

#### Issue 2: "OAuth consent screen not configured"
- **Solution**: Complete the OAuth consent screen setup in Google Console

#### Issue 3: "Client ID not found"
- **Solution**: Verify the Client ID and Secret are correctly entered in Django admin

#### Issue 4: "Site not found"
- **Solution**: Make sure your site is added to the Social Application in Django admin

### Debug Steps

1. **Check Django logs** for OAuth errors
2. **Verify Google Console** settings match your Django configuration
3. **Check Django admin** Social Applications configuration
4. **Test with different browsers** to rule out browser-specific issues

## 📱 **Mobile Considerations**

### Responsive Design
- OAuth buttons are already responsive
- Test on mobile devices to ensure proper display

### Mobile OAuth Flow
- Google handles mobile OAuth automatically
- No additional configuration needed

## 🔄 **Maintenance**

### Regular Tasks
- **Monitor OAuth usage** in Google Cloud Console
- **Update OAuth consent screen** if you change app features
- **Review authorized domains** when deploying to new environments

### Security Best Practices
- **Keep Client Secret secure** - never commit to version control
- **Use environment variables** for sensitive configuration
- **Regularly review OAuth permissions** and scope requirements

## 📚 **Additional Resources**

- [Django Allauth Documentation](https://django-allauth.readthedocs.io/)
- [Google OAuth 2.0 Documentation](https://developers.google.com/identity/protocols/oauth2)
- [Google Cloud Console](https://console.cloud.google.com/)

## 🎯 **Next Steps**

After completing this setup:

1. **Test thoroughly** with multiple Google accounts
2. **Customize the OAuth flow** if needed (e.g., additional user data)
3. **Add other OAuth providers** (Facebook, GitHub, etc.)
4. **Implement user profile completion** after OAuth login

---

**Bridge Academy** - Secure, modern authentication with Google OAuth! 🎓✨
