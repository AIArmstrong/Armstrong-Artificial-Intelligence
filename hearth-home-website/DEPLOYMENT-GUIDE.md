# 🚀 Hearth & Home Website - Deployment Guide

## 📋 Quick Start (Windows)

### Option 1: One-Click Start (Recommended)
1. **Double-click `start-website.bat`**
2. **Wait for the build to complete** (first time takes 2-3 minutes)
3. **Access your website** at https://localhost:8443
4. **Review and test** all functionality

### Option 2: Manual Docker Commands
```bash
# Build and start
docker-compose up --build -d

# Check status
docker-compose ps

# View logs
docker-compose logs -f

# Stop
docker-compose down
```

### Option 3: Development Mode
```bash
# Start with automatic rebuild
docker-compose up --build

# This shows logs in real-time
```

## 🧪 Testing Your Website

### Automated Testing
**Double-click `test-website.bat`** to run all tests automatically.

### Manual Testing Checklist

#### ✅ Basic Functionality
- [ ] Website loads at https://localhost:8443
- [ ] HTTP redirects to HTTPS
- [ ] All sections scroll smoothly
- [ ] Mobile menu works on smaller screens
- [ ] Forms accept input without errors

#### ✅ Form Testing
- [ ] Cash offer form validates required fields
- [ ] Contact form sends properly
- [ ] Phone number formats automatically
- [ ] Email validation works
- [ ] Error messages display correctly
- [ ] Success messages appear after submission

#### ✅ Visual Testing
- [ ] All colors and fonts display correctly
- [ ] Images load (placeholder images for now)
- [ ] Responsive design works on mobile
- [ ] Animations and hover effects work
- [ ] FAQ accordion expands/collapses

#### ✅ Technical Testing
- [ ] HTTPS certificate works (will show warning for self-signed)
- [ ] Page loads in under 3 seconds
- [ ] No JavaScript errors in browser console
- [ ] SEO meta tags are present
- [ ] Accessibility features work

## 🌍 Making It Live (Production)

### 1. Content Customization
**Before going live, update these items:**

#### Contact Information
- [ ] Phone number: Change from `(555) HEARTH` to real number
- [ ] Email: Update `info@hearthandhomeTX.com` to your domain
- [ ] Address: Add your real business address
- [ ] Service areas: Update to your actual coverage areas

#### Business Information
- [ ] Company name (if different from "Hearth & Home")
- [ ] Testimonials: Add real customer testimonials
- [ ] Team photos: Add actual team member photos
- [ ] About section: Customize your story
- [ ] Credentials: Add your actual BBB rating, licenses

#### Images
- [ ] Replace placeholder images in `/assets/images/`
- [ ] Add testimonial photos
- [ ] Add property photos
- [ ] Add team/company photos
- [ ] Update favicon if desired

### 2. Technical Configuration

#### Real SSL Certificates
```bash
# Replace self-signed certificates with real ones
# Copy your certificates to:
./ssl/hearth-home.crt    # Your SSL certificate
./ssl/hearth-home.key    # Your private key

# Or use Let's Encrypt:
# Update docker-compose.yml to include Certbot
```

#### Domain Configuration
1. **Update nginx configuration:**
   - Change `server_name` in `site.conf`
   - Update `localhost` references to your domain

2. **Update DNS:**
   - Point your domain to your server IP
   - Configure A records for your domain

#### Form Processing
**Currently forms show demo responses. For production:**

1. **Set up a backend API** (Node.js, PHP, Python, etc.)
2. **Configure email sending** (SMTP, SendGrid, etc.)
3. **Update API endpoints** in `site.conf`
4. **Add database storage** for leads

Example backend integration:
```nginx
# In site.conf, replace demo endpoints with:
location /api/cash-offer {
    proxy_pass http://your-backend:3000/api/cash-offer;
    proxy_set_header Host $host;
    proxy_set_header X-Real-IP $remote_addr;
}
```

### 3. Analytics & Tracking

#### Google Analytics
1. **Get your GA4 Measurement ID**
2. **Add to `scripts/main.js`:**
```javascript
// Replace 'GA_MEASUREMENT_ID' with your actual ID
gtag('config', 'GA_MEASUREMENT_ID');
```

#### Facebook Pixel
1. **Get your Pixel ID**
2. **Add tracking code to `index.html` head section**

#### Call Tracking
- Set up call tracking with your provider
- Update phone numbers to use tracking numbers

### 4. Production Hosting Options

#### Option 1: VPS/Dedicated Server
```bash
# Install Docker on your server
curl -fsSL https://get.docker.com -o get-docker.sh
sh get-docker.sh

# Upload your website files
scp -r ./hearth-home-website/ user@yourserver:/var/www/

# Run on server
cd /var/www/hearth-home-website
docker-compose up -d
```

#### Option 2: Cloud Hosting (AWS, DigitalOcean, etc.)
- Use Docker container services
- Configure load balancer
- Set up auto-scaling
- Configure monitoring

#### Option 3: Traditional Web Hosting
- Extract files from Docker container
- Upload to web hosting provider
- Configure HTTPS through hosting provider
- Set up form processing through hosting provider

## 📊 Performance Optimization

### Before Launch
- [ ] Optimize images (compress, convert to WebP)
- [ ] Minify CSS and JavaScript
- [ ] Enable CDN for static assets
- [ ] Configure caching headers
- [ ] Test page speed (aim for <3 seconds)

### Monitoring Setup
- [ ] Set up uptime monitoring
- [ ] Configure error logging
- [ ] Set up performance monitoring
- [ ] Create backup procedures

## 🔒 Security Checklist

### SSL/HTTPS
- [ ] Real SSL certificate installed
- [ ] HSTS headers configured
- [ ] Mixed content warnings resolved

### Security Headers
- [ ] CSP (Content Security Policy) configured
- [ ] XSS protection enabled
- [ ] Click-jacking protection enabled
- [ ] MIME type sniffing disabled

### Server Security
- [ ] Server access restricted
- [ ] Regular security updates
- [ ] Firewall configured
- [ ] Failed login protection

## 🐛 Troubleshooting

### Website Won't Start
```bash
# Check Docker is running
docker --version

# Check for port conflicts
netstat -an | findstr :8443
netstat -an | findstr :443

# Rebuild containers
docker-compose down
docker-compose up --build
```

### SSL Certificate Issues
```bash
# Regenerate self-signed certificate
openssl req -x509 -nodes -days 365 -newkey rsa:2048 \
  -keyout ssl/hearth-home.key \
  -out ssl/hearth-home.crt \
  -subj "/C=US/ST=TX/L=Austin/O=Hearth & Home/CN=localhost"
```

### Performance Issues
```bash
# Check container resources
docker stats

# Check logs for errors
docker-compose logs

# Monitor system resources
```

## 📞 Support & Maintenance

### Regular Maintenance
- **Weekly:** Check uptime and performance
- **Monthly:** Update security patches
- **Quarterly:** Review analytics and optimize
- **Annually:** Review and update content

### Getting Help
- Check container logs: `docker-compose logs`
- Test endpoints: Run `test-website.bat`
- Review configuration files
- Check Docker container status

### Updating the Website
1. **Backup current version**
2. **Update files as needed**
3. **Test locally first**
4. **Deploy with:** `docker-compose up --build -d`

---

**🏠 Ready to help families find their way home!**

*Need assistance? Review the logs, check the configuration files, and ensure all requirements are met.*