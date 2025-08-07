# Hearth & Home Website Organization Progress

## Current Status
Due to system limitations preventing batch script execution, manual organization is in progress.

## Completed Tasks

### ✅ Directory Structure Created
```
Hearth and Home/
├── website/
│   ├── README.md (Created - Overview of structure)
│   └── src/
│       ├── pages/
│       │   └── index.html (Created - Main landing page with updated paths)
│       └── scripts/
│           └── main.js (Created - Complete JavaScript functionality)
```

### ✅ Files Successfully Organized
1. **Main Website Structure** - `website/README.md`
2. **Landing Page** - `website/src/pages/index.html` 
3. **JavaScript** - `website/src/scripts/main.js`
4. **Organization Script** - `organize_website_files.py` (For future use)

## Remaining Files to Organize

### HTML Pages (to `website/src/pages/`)
- about.html
- faq.html
- how-it-works.html
- why-choose-us.html
- 404.html
- 50x.html

### Area Pages (to `website/src/pages/areas/`)
- areas/austin.html

### Situation Pages (to `website/src/pages/situations/`)
- situations/divorce.html
- situations/foreclosure.html
- situations/inherited.html
- situations/relocation.html
- situations/repairs.html

### Legal Pages (to `website/src/pages/legal/`)
- legal/disclaimer.html
- legal/privacy-policy.html
- legal/terms-of-service.html

### Styles (to `website/src/styles/`)
- styles/main.css
- styles/modern-hearth.css

### Scripts (to `website/src/scripts/`)
- scripts/modern-animations.js (already have main.js)

### Assets (to `website/src/assets/`)
- assets/favicon.svg

### Deployment Files (to `website/deployment/`)
- Dockerfile
- docker-compose.yml
- nginx.conf
- site.conf
- package.json
- start-website.bat
- stop-website.bat
- test-website.bat
- docker-test-orchestration.sh
- DEPLOYMENT-GUIDE.md

### Testing Files (to `website/testing/`)
- All test-related Python scripts
- Test reports (*.md files)
- Test result JSON files
- Playwright test scripts

### Documentation (to `website/documentation/`)
- README.md (from hearth-home-website)
- REVIEW-PHASE-*.md files
- Other documentation files

## Important Path Updates Required

After organization, the following path references in HTML files need updating:
- CSS paths: `styles/` → `../../styles/`
- Script paths: `scripts/` → `../../scripts/`
- Asset paths: `assets/` → `../../assets/`
- Internal page links need to reflect new structure

## Next Steps

1. Continue manual file organization
2. Update all path references in HTML files
3. Create comprehensive testing checklist
4. Verify all links and resources work from new location
5. Archive original hearth-home-website folder after verification

## Manual Organization Commands

To continue organization manually, use these patterns:

### For HTML files:
```python
# Read from: C:\Users\Brandon\AAI\hearth-home-website\[filename]
# Write to: C:\Users\Brandon\AAI\Hearth and Home\website\src\pages\[filename]
```

### For CSS files:
```python
# Read from: C:\Users\Brandon\AAI\hearth-home-website\styles\[filename]
# Write to: C:\Users\Brandon\AAI\Hearth and Home\website\src\styles\[filename]
```

### For deployment files:
```python
# Read from: C:\Users\Brandon\AAI\hearth-home-website\[filename]
# Write to: C:\Users\Brandon\AAI\Hearth and Home\website\deployment\[filename]
```

## File Count Summary
- **Total Files to Organize**: ~50 files
- **Completed**: 4 files
- **Remaining**: ~46 files
- **Progress**: 8%