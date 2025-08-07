# Hearth & Home Website Manual Organization Guide

## Overview
This guide provides instructions for manually organizing the Hearth & Home website files from the `hearth-home-website` folder into a properly structured directory within the `Hearth and Home` folder.

## Available Organization Methods

### Method 1: Run the Simple Batch File
```batch
cd "C:\Users\Brandon\AAI\Hearth and Home"
organize-simple.bat
```
This will automatically copy all files to their proper locations.

### Method 2: Run the Python Script
```python
cd "C:\Users\Brandon\AAI\Hearth and Home"
python organize_website_files.py
```
This provides more detailed logging and error handling.

### Method 3: Manual PowerShell Commands
Open PowerShell as Administrator and run:
```powershell
# Set source and target paths
$source = "C:\Users\Brandon\AAI\hearth-home-website"
$target = "C:\Users\Brandon\AAI\Hearth and Home\website"

# Create directory structure
New-Item -Path "$target\src\pages" -ItemType Directory -Force
New-Item -Path "$target\src\pages\areas" -ItemType Directory -Force
New-Item -Path "$target\src\pages\situations" -ItemType Directory -Force
New-Item -Path "$target\src\pages\legal" -ItemType Directory -Force
New-Item -Path "$target\src\scripts" -ItemType Directory -Force
New-Item -Path "$target\src\styles" -ItemType Directory -Force
New-Item -Path "$target\src\assets" -ItemType Directory -Force
New-Item -Path "$target\deployment" -ItemType Directory -Force
New-Item -Path "$target\testing" -ItemType Directory -Force
New-Item -Path "$target\documentation" -ItemType Directory -Force

# Copy files (example for HTML pages)
Copy-Item "$source\*.html" "$target\src\pages\" -Force
Copy-Item "$source\areas\*.html" "$target\src\pages\areas\" -Force
Copy-Item "$source\situations\*.html" "$target\src\pages\situations\" -Force
Copy-Item "$source\legal\*.html" "$target\src\pages\legal\" -Force

# Copy scripts, styles, and assets
Copy-Item "$source\scripts\*" "$target\src\scripts\" -Force
Copy-Item "$source\styles\*" "$target\src\styles\" -Force
Copy-Item "$source\assets\*" "$target\src\assets\" -Force

# Copy deployment files
Copy-Item "$source\Docker*" "$target\deployment\" -Force
Copy-Item "$source\*.bat" "$target\deployment\" -Force
Copy-Item "$source\*.sh" "$target\deployment\" -Force
Copy-Item "$source\nginx.conf" "$target\deployment\" -Force
Copy-Item "$source\site.conf" "$target\deployment\" -Force
Copy-Item "$source\package.json" "$target\deployment\" -Force

# Copy testing files
Copy-Item "$source\*test*.py" "$target\testing\" -Force
Copy-Item "$source\*TEST*.md" "$target\testing\" -Force
Copy-Item "$source\playwright*.py" "$target\testing\" -Force

# Copy documentation
Copy-Item "$source\README.md" "$target\documentation\" -Force
Copy-Item "$source\REVIEW*.md" "$target\documentation\" -Force
```

## Target Directory Structure

```
Hearth and Home/
├── website/
│   ├── src/
│   │   ├── pages/              # All HTML pages
│   │   │   ├── index.html      # Main landing page
│   │   │   ├── about.html      # About page
│   │   │   ├── faq.html        # FAQ page
│   │   │   ├── how-it-works.html
│   │   │   ├── why-choose-us.html
│   │   │   ├── 404.html        # Error pages
│   │   │   ├── 50x.html
│   │   │   ├── areas/          # Location-specific pages
│   │   │   │   └── austin.html
│   │   │   ├── situations/     # Situation-specific pages
│   │   │   │   ├── divorce.html
│   │   │   │   ├── foreclosure.html
│   │   │   │   ├── inherited.html
│   │   │   │   ├── relocation.html
│   │   │   │   └── repairs.html
│   │   │   └── legal/          # Legal pages
│   │   │       ├── disclaimer.html
│   │   │       ├── privacy-policy.html
│   │   │       └── terms-of-service.html
│   │   ├── scripts/            # JavaScript files
│   │   │   ├── main.js
│   │   │   └── modern-animations.js
│   │   ├── styles/             # CSS files
│   │   │   ├── main.css
│   │   │   └── modern-hearth.css
│   │   └── assets/             # Static assets
│   │       └── favicon.svg
│   ├── deployment/             # Deployment configurations
│   │   ├── Dockerfile
│   │   ├── docker-compose.yml
│   │   ├── nginx.conf
│   │   ├── site.conf
│   │   ├── package.json
│   │   ├── start-website.bat
│   │   ├── stop-website.bat
│   │   └── test-website.bat
│   ├── testing/                # Test files
│   │   ├── *test*.py           # Python test scripts
│   │   ├── playwright*.py      # Playwright tests
│   │   └── *TEST*.md           # Test reports
│   └── documentation/          # Project documentation
│       ├── README.md
│       └── REVIEW-*.md         # Review documents
```

## Post-Organization Tasks

### 1. Update Path References
After files are organized, update the following path references in HTML files:

#### In pages under `website/src/pages/`:
```html
<!-- Old paths -->
<link rel="stylesheet" href="styles/main.css">
<script src="scripts/main.js"></script>
<link rel="icon" href="assets/favicon.svg">

<!-- New paths (from pages folder) -->
<link rel="stylesheet" href="../styles/main.css">
<script src="../scripts/main.js"></script>
<link rel="icon" href="../assets/favicon.svg">
```

#### In pages under `website/src/pages/areas/`, `situations/`, or `legal/`:
```html
<!-- New paths (from subdirectories) -->
<link rel="stylesheet" href="../../styles/main.css">
<script src="../../scripts/main.js"></script>
<link rel="icon" href="../../assets/favicon.svg">
```

### 2. Update Internal Links
Update navigation links to reflect new structure:
```html
<!-- Old -->
<a href="situations/foreclosure.html">

<!-- New (from main pages) -->
<a href="situations/foreclosure.html">

<!-- New (from subdirectories back to main) -->
<a href="../index.html">
```

### 3. Test the Website
1. Open `website/src/pages/index.html` in a browser
2. Verify all styles load correctly
3. Test all navigation links
4. Check that JavaScript functionality works
5. Verify favicon displays

### 4. Update Deployment Scripts
Update paths in deployment scripts:
- In `start-website.bat`: Update paths to point to new location
- In `docker-compose.yml`: Update volume mappings
- In `nginx.conf`: Update root directory paths

## Files Already Organized

The following files have already been created in the organized structure:
1. `website/README.md` - Structure overview
2. `website/src/pages/index.html` - Main page (with updated paths)
3. `website/src/scripts/main.js` - Complete JavaScript
4. `organize_website_files.py` - Python organization script
5. `organize-simple.bat` - Batch organization script
6. `ORGANIZATION-PROGRESS.md` - Progress tracking
7. `MANUAL-ORGANIZATION-GUIDE.md` - This guide

## Verification Checklist

After organization, verify:
- [ ] All HTML files are in correct directories
- [ ] CSS files are in `src/styles/`
- [ ] JavaScript files are in `src/scripts/`
- [ ] Assets are in `src/assets/`
- [ ] Deployment files are in `deployment/`
- [ ] Test files are in `testing/`
- [ ] Documentation is in `documentation/`
- [ ] Path references are updated in HTML files
- [ ] Website loads correctly from new location
- [ ] All links work properly
- [ ] Original files are preserved as backup

## Support Files Created

- **organize_website_files.py** - Comprehensive Python script for organization
- **organize-simple.bat** - Simple Windows batch script
- **ORGANIZATION-PROGRESS.md** - Tracks organization progress
- **MANUAL-ORGANIZATION-GUIDE.md** - This comprehensive guide

## Next Steps

1. Choose one of the three methods above to complete organization
2. Update all path references
3. Test the website thoroughly
4. Archive or remove the original `hearth-home-website` folder once verified
5. Update any CI/CD pipelines or deployment scripts to use new location

## Notes

- The original `hearth-home-website` folder remains untouched as a backup
- The `organize-files.bat` in the root was attempting complex operations that Windows batch doesn't support well
- The new simplified scripts handle the organization more reliably
- All path updates can be done with a find-and-replace operation in your code editor