# Cloudinary Image Upload Setup Guide

This guide will help you set up Cloudinary for product image uploads in the Store Keeper Portal.

## What is Cloudinary?

Cloudinary is a cloud-based image and video management service that provides:
- Secure image storage
- Automatic image optimization
- Fast CDN delivery
- Image transformations
- Free tier available

## Setup Steps

### 1. Create a Cloudinary Account

1. Go to [https://cloudinary.com](https://cloudinary.com)
2. Sign up for a free account
3. Verify your email address
4. Log in to your Cloudinary dashboard

### 2. Get Your Credentials

1. Once logged in, you'll see your dashboard
2. Look for the "Account Details" section
3. You'll find three important values:
   - **Cloud Name**: Your unique cloud identifier
   - **API Key**: Your API key for authentication
   - **API Secret**: Your secret key (keep this secure!)

### 3. Configure the Application

#### Option A: Using Environment Variables (Recommended)

**On Windows (PowerShell):**
```powershell
$env:CLOUDINARY_CLOUD_NAME="your-cloud-name"
$env:CLOUDINARY_API_KEY="your-api-key"
$env:CLOUDINARY_API_SECRET="your-api-secret"
```

**On Windows (Command Prompt):**
```cmd
set CLOUDINARY_CLOUD_NAME=your-cloud-name
set CLOUDINARY_API_KEY=your-api-key
set CLOUDINARY_API_SECRET=your-api-secret
```

**On Linux/Mac:**
```bash
export CLOUDINARY_CLOUD_NAME="your-cloud-name"
export CLOUDINARY_API_KEY="your-api-key"
export CLOUDINARY_API_SECRET="your-api-secret"
```

#### Option B: Update main.py (Not Recommended for Production)

Find this section in `main.py`:
```python
cloudinary.config(
    cloud_name=os.environ.get('CLOUDINARY_CLOUD_NAME', 'your-cloud-name'),
    api_key=os.environ.get('CLOUDINARY_API_KEY', 'your-api-key'),
    api_secret=os.environ.get('CLOUDINARY_API_SECRET', 'your-api-secret')
)
```

Replace the default values with your actual credentials.

### 4. Install Dependencies

Make sure you have installed the cloudinary package:
```bash
pip install cloudinary
```

Or install all dependencies:
```bash
pip install -r requirements.txt
```

### 5. Test the Upload

1. Run the application: `python main.py`
2. Log in to the portal
3. Go to Products > Add New Product
4. Fill in the product details
5. Click "Choose File" and select an image
6. You'll see a preview of the image
7. Click "Add Product"
8. The image will be uploaded to Cloudinary and the URL will be saved

## How It Works

### Adding a Product
1. User selects an image file from their computer
2. JavaScript shows a preview of the image
3. When the form is submitted, the image is uploaded to Cloudinary
4. Cloudinary returns a secure URL for the image
5. The URL is saved in the database with the product

### Editing a Product
1. Current image is displayed (if exists)
2. User can upload a new image to replace it
3. New image is uploaded to Cloudinary
4. Database is updated with the new URL

## Image Storage

- All product images are stored in the `products/` folder on Cloudinary
- Images are automatically optimized for web delivery
- Images are served via Cloudinary's fast CDN
- Original images are preserved

## Features

✅ File type validation (only images accepted)
✅ Image preview before upload
✅ Automatic optimization
✅ Secure HTTPS URLs
✅ CDN delivery for fast loading
✅ Support for both upload and URL input

## Troubleshooting

### Error: "Invalid credentials"
- Check that your Cloud Name, API Key, and API Secret are correct
- Make sure there are no extra spaces in the values

### Error: "Upload failed"
- Check your internet connection
- Verify your Cloudinary account is active
- Check if you've reached your free tier limits

### Environment variables not working
- Make sure you set them in the same terminal/command prompt where you run the app
- Restart your terminal after setting environment variables
- On Windows, you may need to restart your IDE/editor

### Images not displaying
- Check that the image URL is properly saved in the database
- Verify the Cloudinary URL is accessible in your browser
- Check browser console for any errors

## Free Tier Limits

Cloudinary's free tier includes:
- 25 GB storage
- 25 GB bandwidth per month
- 25,000 transformations per month

This is usually enough for small to medium-sized stores. For larger needs, consider upgrading to a paid plan.

## Security Best Practices

1. ✅ Always use environment variables for credentials
2. ✅ Never commit credentials to version control
3. ✅ Keep your API Secret secure
4. ✅ Use HTTPS for all uploads
5. ✅ Validate file types before upload
6. ✅ Set upload presets in Cloudinary for additional security

## Additional Resources

- [Cloudinary Documentation](https://cloudinary.com/documentation)
- [Python SDK Guide](https://cloudinary.com/documentation/django_integration)
- [Cloudinary Dashboard](https://cloudinary.com/console)

