# 🏠 Hearth & Home - Real Estate Investment Website

A professional, HTTPS-enabled website for real estate investors built with modern web technologies and optimized for performance, security, and conversions.

## 🚀 Quick Start

### Using Docker (Recommended)

1. **Build and run the website:**
   ```bash
   npm run dev
   # or
   docker-compose up --build
   ```

2. **Access the website:**
   - **HTTPS (Primary):** https://localhost:8443
   - **HTTP (Redirects to HTTPS):** http://localhost

3. **Check health status:**
   ```bash
   npm run health
   # or
   curl -k https://localhost:8443/health
   ```

### Manual Setup

If you prefer to run without Docker:

1. Serve the files using any web server (Apache, Nginx, Python, Node.js, etc.)
2. Ensure HTTPS is configured for production use
3. Point your web server to serve files from this directory

## 📁 Project Structure

```
hearth-home-website/
├── index.html              # Main website file
├── styles/
│   └── main.css            # All website styles
├── scripts/
│   └── main.js             # Website functionality
├── assets/
│   ├── images/             # Website images
│   └── favicon.svg         # Website icon
├── docker-compose.yml      # Docker orchestration
├── Dockerfile             # Container configuration
├── nginx.conf             # Nginx main config
├── site.conf              # Site-specific config
├── package.json           # Project metadata
└── README.md              # This file
```

## 🎯 Features

### 🔒 Security Features
- **HTTPS by default** with automatic HTTP to HTTPS redirects
- **SSL/TLS encryption** with modern cipher suites
- **Security headers** (HSTS, CSP, X-Frame-Options, etc.)
- **Rate limiting** to prevent abuse
- **Input validation** and XSS protection

### 📱 User Experience
- **Responsive design** works on all devices
- **Fast loading** with optimized assets and caching
- **Accessibility** compliant (WCAG guidelines)
- **SEO optimized** with proper meta tags and structure
- **Progressive enhancement** for all browsers

### 🏢 Business Features
- **Lead capture forms** with validation
- **Property valuation** request system
- **Testimonials** and social proof
- **FAQ section** with accordion interface
- **Contact methods** (phone, email, forms)
- **Service areas** and situations covered

### ⚡ Performance Features
- **Nginx** web server with HTTP/2
- **Gzip compression** for faster loading
- **Asset caching** with proper cache headers
- **Image optimization** ready
- **Core Web Vitals** optimized

## 🛠️ Available Commands

```bash
# Development
npm run dev          # Build and run in development mode
npm run build        # Build the Docker image
npm run start        # Start the containers
npm run stop         # Stop the containers

# Monitoring
npm run logs         # View container logs
npm run health       # Check website health
npm run monitor      # Start with log monitoring
npm run cache        # Start with Redis caching

# Maintenance
npm run clean        # Remove all containers and images
npm run ssl-check    # Verify SSL certificate
```

## 🔧 Configuration

### Environment Variables

You can customize the website using environment variables in `docker-compose.yml`:

- `SERVER_NAME`: Domain name (default: localhost)
- `SSL_PROTOCOLS`: SSL/TLS versions (default: TLSv1.2 TLSv1.3)

### Custom SSL Certificates

For production, replace the self-signed certificates:

1. Place your SSL certificates in the `ssl/` directory:
   - `hearth-home.crt` (certificate file)
   - `hearth-home.key` (private key file)

2. Update the volume mount in `docker-compose.yml` if needed

### API Endpoints

The website includes mock API endpoints for demonstration:

- `POST /api/cash-offer` - Property cash offer requests
- `POST /api/contact` - General contact form submissions

Replace these with real backend endpoints in production.

## 📊 Analytics & Tracking

The website is prepared for analytics integration:

- **Google Analytics 4** ready
- **Facebook Pixel** ready
- **Custom event tracking** for conversions
- **Form submission tracking**
- **Phone call tracking**

Add your tracking IDs to the JavaScript file to enable analytics.

## 🎨 Customization

### Colors and Branding

The website uses CSS custom properties (variables) for easy customization:

```css
:root {
    --primary-color: #8B4513;      /* Warm Brown */
    --secondary-color: #D4A574;    /* Cream Gold */
    --accent-color: #2F5233;       /* Forest Green */
    /* ... more variables */
}
```

### Content Updates

- **Copy/Text**: Edit the content directly in `index.html`
- **Images**: Replace images in the `assets/images/` directory
- **Styles**: Modify `styles/main.css` for visual changes
- **Functionality**: Update `scripts/main.js` for behavior changes

### Adding New Pages

1. Create new HTML files following the same structure as `index.html`
2. Update navigation links
3. Add corresponding routes in `site.conf` if needed

## 🔍 SEO Optimization

The website includes comprehensive SEO features:

- **Meta tags** for title, description, and keywords
- **Open Graph** tags for social media sharing
- **Structured data** markup ready
- **Sitemap.xml** automatically generated
- **Robots.txt** configured
- **Mobile-friendly** and responsive design

## 🚨 Production Deployment

### Before Going Live:

1. **Update SSL certificates** with real certificates from a CA
2. **Configure real API endpoints** for form submissions
3. **Add analytics tracking codes**
4. **Update contact information** (phone numbers, addresses)
5. **Test all functionality** thoroughly
6. **Run security scans** and performance audits
7. **Set up monitoring** and backup procedures

### Recommended Production Setup:

- Use a reverse proxy (CloudFlare, AWS CloudFront)
- Implement real form processing backend
- Set up database for lead management
- Configure email notifications
- Add monitoring and logging
- Regular security updates

## 📈 Performance Benchmarks

Expected performance metrics:

- **Loading Speed**: < 2 seconds
- **Lighthouse Score**: 90+
- **Core Web Vitals**: Pass
- **Security Headers**: A+ rating
- **SSL Test**: A+ rating

## 🐛 Troubleshooting

### Common Issues:

**Port already in use:**
```bash
docker-compose down
# or change ports in docker-compose.yml
```

**SSL certificate errors:**
```bash
# Regenerate self-signed certificates
npm run ssl-check
```

**Website not accessible:**
```bash
# Check container status
docker-compose ps
npm run logs
```

### Debug Mode:

Add to `docker-compose.yml` for debugging:
```yaml
environment:
  - DEBUG=1
  - NGINX_DEBUG=1
```

## 📞 Support

For technical support or questions:

- Check the logs: `npm run logs`
- Verify health: `npm run health`
- Review configuration files
- Check Docker container status

## 📄 License

This project is proprietary software owned by Hearth & Home. Unauthorized use, distribution, or modification is prohibited.

---

**Built with ❤️ by the Hearth & Home Development Team**

*Making every property transition feel like coming home.*